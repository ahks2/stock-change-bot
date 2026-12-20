import smtplib
import requests
import finnhub
from email.message import EmailMessage

STOCK_SYMBOL = "TSLA"
COMPANY_NAME = "Tesla"
SENDER_EMAIL = ""
RECIEVER_EMAIL = "RECIEVER"
##---------getting closing stock price of two last days----------##
PARAMS = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : STOCK_SYMBOL,
    "apikey" : "API KEY"
}
URL = 'https://www.alphavantage.co/query?'
daily_candle = requests.get(url=URL,params=PARAMS).json()

last_day = list(daily_candle["Time Series (Daily)"])[0]
day_before_that = list(daily_candle["Time Series (Daily)"])[1]

last_day_close = float(daily_candle["Time Series (Daily)"][last_day]["4. close"])
day_before_that_close = float(daily_candle["Time Series (Daily)"][day_before_that]["4. close"])
percentage_change = round((last_day_close - day_before_that_close)/day_before_that_close*100,2)
if percentage_change>0 :
    percentage_change = f"+{percentage_change}"
else :
    pass

##---------getting the news of what happend in between----------##

finnhub_client = finnhub.Client(api_key="")

news_api = finnhub_client.company_news(STOCK_SYMBOL, _from=day_before_that, to=last_day)
news_change = []
for a in range(len(news_api)):
    if COMPANY_NAME in news_api[a]['headline']:
        news_change.append(news_api[a]['headline'])
news_change_str = "\n\n".join(news_change)

##---------email thes two out comes to ourselves----------##

msg = EmailMessage()
msg["Subject"] = f"{STOCK_SYMBOL} experienced {percentage_change}% change"
msg["From"] = SENDER_EMAIL
msg["To"] = RECIEVER_EMAIL

msg.set_content(news_change_str) 

with smtplib.SMTP("smtp.gmail.com", 587) as connection:
    connection.starttls()
    connection.login(SENDER_EMAIL, "")
    connection.send_message(msg)
##-------------------##
