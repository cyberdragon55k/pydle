import resend

resend.api_key = "re_xxxxxxxxx"

r = resend.Emails.send({
  "from": "onboarding@resend.dev",
  "to": "@gmail.com",
  "subject": "Hello World",
  "html": "<p>Congrats on sending your <strong>first email</strong>!</p>"
})
