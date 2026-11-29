Title: Your profile and device tokens
Order: 10
Summary: Your name, password, email address and appearance, and tokens for devices.
Screens: users/profile, user/devices

## Profile

**User Profile** shows your account and changes your name, password and email address; each change asks for your
current password, and a new email address is confirmed by email.

![](shot:gui-vanilla/vanilla-profile)

To change your name, enter it under **Profile Settings** with your current password, and click **Update Profile**.

![](shot:steps-vanilla/vanilla-profile-01-name)

![](shot:steps-vanilla/vanilla-profile-02-saved)

**Appearance** chooses the theme: **Default**, **E-Ink** for e-ink displays, or **Stylized Sci-Fi Compact**. Light or
dark mode is switched in the navigation bar.

## Device tokens

A device token lets a device, such as a lab display, use Cupcake Vanilla as you without your password.

![](shot:gui-vanilla/vanilla-devices)

**New Token** creates one with a label, a description, read-only or read and write access, and an optional expiry
date. Copy the token when it is shown: it is not shown again. **Rotate token** replaces a token, and **Delete**
removes it; both ask for confirmation, because devices using the token stop working.

1. Click **New Token**, give it a label, and click **Create**.

    ![](shot:steps-vanilla/vanilla-device-01-new)

2. Copy the token into the device, then click **Done**.

    ![](shot:steps-vanilla/vanilla-device-02-created)

3. To replace it, click **Rotate token** and confirm; the new token is shown once.

    ![](shot:steps-vanilla/vanilla-device-03-rotate)

4. To delete it, click **Delete** and confirm.

    ![](shot:steps-vanilla/vanilla-device-04-delete)
