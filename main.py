import smtplib
from os import getenv
from dotenv import load_dotenv
from random import choice
from datetime import datetime

load_dotenv()

def get_env_or_raise(var_name: str) -> str:
    value = getenv(var_name)
    if not value:
        raise ValueError(f"Missing required environment variable: {var_name}")
    return value

SMTP_PROVIDER = get_env_or_raise('SMTP_PROVIDER')
PORT = get_env_or_raise('PORT')
PASSWORD = get_env_or_raise('PASSWORD')
SENDER_EMAIL = get_env_or_raise('SENDER_EMAIL')
RECEIVER_EMAIL = get_env_or_raise('SENDER_EMAIL')

if not all([SENDER_EMAIL, PORT, PASSWORD, RECEIVER_EMAIL]):
   raise ValueError('One or more required environment variables are missing')

try:
  with smtplib.SMTP(SMTP_PROVIDER, int(PORT)) as smtp_connection:
    smtp_connection.starttls()
    weekday = datetime.now().weekday()

    msg= ''

    try:
       with open('quotes.txt', 'r') as quotes_file:
        quotes = quotes_file.readlines()

        msg = f'''
        From: {SENDER_EMAIL}
        To: {RECEIVER_EMAIL}
        Subject: Monday quote

        {choice(quotes)}
      '''
    except FileNotFoundError as file_404:
       print('Missing quotes file', file_404)

    smtp_connection.login(SENDER_EMAIL, PASSWORD)

    if weekday == 0:
      smtp_connection.sendmail(from_addr=SENDER_EMAIL, to_addrs=RECEIVER_EMAIL, msg=msg)
except Exception as e:
  print(f'Error while sending email => \n {e}')
else:
  print('Email sent successfully!')
finally:
  print('\nFinished mailing process.')