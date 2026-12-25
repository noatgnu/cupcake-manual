Title: Timers
Order: 07
Summary: Running, pausing and resetting countdown timers on timed session steps.

Any protocol step with a duration displays a shared countdown timer inside its session. Starting, stopping or resetting
a timer updates it live for everyone viewing the same session across devices, and schedules a local completion alert on
your Mac.

Timers under an hour count down as minutes and seconds, such as 12:30. Longer timers add hours, so a four-hour step
starts at 4:00:00. Step lists show durations in short form, such as 1h 30m or 1d 4h.

## Controlling a step timer

1. Open a session running a protocol with timed steps (see [Sessions]({filename}sessions.md)). Each timed step shows its
   full duration beside **Start**.

    ![](shot:steps-macos/timer-01-step)

2. Click **Start** to begin the countdown. A pulsing red indicator appears next to both the section header and the
   active step while the timer is running, alongside **Stop** and **Reset** controls.

    ![](shot:steps-macos/timer-02-running)

3. Click **Stop** to pause the countdown at its remaining time. Clicking **Start** again resumes from where it stopped.

    ![](shot:steps-macos/timer-03-paused)

4. Click **Reset** to restore the timer to the step's original duration.

    ![](shot:steps-macos/timer-04-reset)

## Working offline

Timers also work when you are offline or have **Work Offline** enabled. Starting, stopping or resetting updates the
countdown and local alert immediately and queues the change to sync automatically once the connection returns.
