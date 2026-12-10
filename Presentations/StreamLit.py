import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.statespace.sarimax import SARIMAX
import calendar
import io
import smtplib
from email.message import EmailMessage
from email.utils import formataddr
import matplotlib.ticker as mticker

st.set_page_config(page_title="Airport Passenger Forecast", layout="centered")
st.title("Airport Passenger Forecast (SARIMA)")

def format_yaxis(ax):
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))

uploaded_file = st.file_uploader("Upload CSV file (Columns: Airport name, Year, Jan, Feb, ..., Dec)", type=["csv"])

if uploaded_file:
    if 'df_raw' not in st.session_state:
        st.session_state.df_raw = pd.read_csv(uploaded_file)
        st.session_state.data_cleaned = False
        st.session_state.forecast_run = False

    # No raw data preview here

    if st.button("Clean Data"):
        df = st.session_state.df_raw.copy()

        df.columns = df.columns.str.strip()
        month_cols = list(calendar.month_name)[1:]
        required_cols = ['Airport name', 'Year'] + month_cols

        if not all(col in df.columns for col in required_cols):
            st.error(f"CSV missing required columns: {required_cols}")
            st.stop()

        df['Year'] = pd.to_numeric(df['Year'], errors='coerce').astype('Int64')
        for col in month_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

        st.session_state.df_cleaned = df
        st.session_state.data_cleaned = True
        st.success("Data cleaned successfully!")

    if st.session_state.get('data_cleaned', False):
        df_sel = st.session_state.df_cleaned

        airports = df_sel['Airport name'].unique().tolist()
        selected_airport = st.selectbox("Select Airport", ["All"] + sorted(airports))

        if selected_airport == "All":
            df_sel_airport = df_sel.copy()
        else:
            df_sel_airport = df_sel[df_sel['Airport name'] == selected_airport]

        month_cols = list(calendar.month_name)[1:]
        df_long = df_sel_airport.melt(id_vars=['Year'], value_vars=month_cols,
                                     var_name='Month', value_name='Passengers')

        month_map = {m: i for i, m in enumerate(month_cols, 1)}
        df_long['MonthNum'] = df_long['Month'].map(month_map)
        df_long['Date'] = pd.to_datetime(df_long['Year'].astype(str) + '-' +
                                        df_long['MonthNum'].astype(str) + '-01')

        ts = df_long.groupby('Date')['Passengers'].sum().sort_index()
        ts = ts.asfreq('MS').fillna(method='ffill')

        st.subheader("Historical Data")
        fig, ax = plt.subplots(figsize=(10, 4))
        sns.lineplot(x=ts.index, y=ts.values, ax=ax, color='blue')
        ax.set_title("Monthly Passengers Over Time")
        ax.set_xlabel("Date")
        ax.set_ylabel("Passengers")
        format_yaxis(ax)
        st.pyplot(fig)

        min_forecast_year = ts.index[-1].year + 1
        year_to_predict = st.number_input("Forecast Year", min_value=min_forecast_year, max_value=2030, value=min_forecast_year)
        month_to_predict = st.selectbox("Forecast Month", month_cols)
        target_date = pd.Timestamp(year=year_to_predict, month=month_map[month_to_predict], day=1)

        last_date = ts.index[-1]
        months_ahead = (target_date.year - last_date.year) * 12 + (target_date.month - last_date.month)
        if months_ahead <= 0:
            st.error("Forecast date must be after last data date.")
            st.stop()

        if st.button("Run Forecast"):
            with st.spinner("Training SARIMA and forecasting..."):
                try:
                    model = SARIMAX(ts, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12))
                    results = model.fit(disp=False)

                    forecast_series = results.get_forecast(steps=months_ahead).predicted_mean
                    forecast_index = pd.date_range(start=last_date + pd.offsets.MonthBegin(1),
                                                   periods=months_ahead, freq='MS')
                    forecast_series.index = forecast_index

                    forecast_value = forecast_series.loc[target_date]

                    st.session_state.forecast_run = True
                    st.session_state.forecast_series = forecast_series
                    st.session_state.forecast_value = forecast_value
                    st.session_state.ts = ts

                    st.success(f"Forecast for {target_date.strftime('%B %Y')}: {int(forecast_value):,} passengers.")

                    fig2, ax2 = plt.subplots(figsize=(10, 4))
                    ax2.plot(ts.index, ts.values, label="Historical", color='blue')
                    ax2.plot(forecast_series.index, forecast_series.values, label="Forecast", color='orange')
                    ax2.set_title(f"Passenger Forecast up to {target_date.strftime('%B %Y')}")
                    ax2.set_xlabel("Date")
                    ax2.set_ylabel("Passengers")
                    ax2.legend()
                    format_yaxis(ax2)
                    st.pyplot(fig2)

                except Exception as e:
                    st.error(f"Forecasting error: {e}")

        st.subheader("Send Forecast Report by Email")
        email_address = st.text_input("Enter email address:")

        def send_email(receiver_email, subject, body, img_bytes, img_filename="forecast.png"):
            SMTP_SERVER = "smtp.gmail.com"
            SMTP_PORT = 587
            SMTP_USERNAME = "airportforecast@gmail.com"       # CHANGE THIS
            SMTP_PASSWORD = "gxiw nbbf rnix jcyx"          # CHANGE THIS

            msg = EmailMessage()
            msg['Subject'] = subject
            msg['From'] = formataddr(("Airport Forecast Team", SMTP_USERNAME))
            msg['To'] = receiver_email
            msg.set_content(body)

            msg.add_attachment(img_bytes.getvalue(), maintype='image', subtype='png', filename=img_filename)

            try:
                with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                    server.starttls()
                    server.login(SMTP_USERNAME, SMTP_PASSWORD)
                    server.send_message(msg)
                return True
            except Exception as e:
                st.error(f"Failed to send email: {e}")
                return False

        if st.button("Send Email"):
            if not email_address:
                st.error("Please enter a valid email address.")
            elif not st.session_state.forecast_run:
                st.error("Please run a forecast first before sending email.")
            else:
                with st.spinner("Generating report and sending email..."):
                    buf = io.BytesIO()
                    fig_email, ax_email = plt.subplots(figsize=(10, 4))
                    ax_email.plot(st.session_state.ts.index, st.session_state.ts.values, label="Historical", color='blue')
                    ax_email.plot(st.session_state.forecast_series.index, st.session_state.forecast_series.values, label="Forecast", color='orange')
                    ax_email.set_title(f"Passenger Forecast up to {target_date.strftime('%B %Y')}")
                    ax_email.set_xlabel("Date")
                    ax_email.set_ylabel("Passengers")
                    ax_email.legend()
                    format_yaxis(ax_email)
                    fig_email.savefig(buf, format='png')
                    buf.seek(0)
                    plt.close(fig_email)

                    body = f"""
Dear User,

Please find below the passenger forecast report.

Airport: {selected_airport if selected_airport != "All" else "All Airports (National Forecast)"}
Forecast Month: {target_date.strftime('%B %Y')}
Expected Passengers: {int(st.session_state.forecast_value):,}

Attached is the forecast plot.

Best regards,
Airport Passenger Forecast Team
"""

                    if send_email(email_address, "Passenger Forecast Report", body, buf):
                        st.success(f"Email sent successfully to {email_address}!")

else:
    st.info("Please upload a CSV file to begin.")
