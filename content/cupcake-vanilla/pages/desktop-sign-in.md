Title: Desktop app: sign-in, passwords and logs
Order: 17
Summary: Choosing how the desktop app signs in, resetting a forgotten password, and reading the backend's log.
Apps: desktop

## How the desktop app signs in

**Management -> Sign-in** chooses what happens when the desktop app opens:

- **Sign in automatically** opens it signed in as the account chosen. Anyone using this computer account can then use
  Cupcake Vanilla, so choose it only on a computer that is yours.

  ![](shot:cupcake-vanilla-wails-launcher/sign-in-02-automatic)

- **Use the login screen** asks for a username and password. **A sign-in lasts** sets how long, from 1 to 90 days,
  before it asks again.

  ![](shot:cupcake-vanilla-wails-launcher/sign-in-01-login-screen)

Choose **Save**. The web server restarts to take the new choice, which takes a few seconds.

## Resetting a forgotten password

**Management -> Reset Password** sets a new password for any account, without the old one. Pick the account, type the
new password twice and choose **Reset**.

![](shot:cupcake-vanilla-wails-launcher/password-reset)

## Logs

When something does not work, the log says why:

- **Management -> Debug Panel** follows the backend's log as it runs, with warnings and errors marked.
- **Management -> Open Log File** opens today's log, which also holds what the desktop app itself did. The desktop app
  keeps the logs of the last 7 days in its [data folder]({filename}desktop-app.md).

![](shot:cupcake-vanilla-wails-launcher/debug-console)
