Title: Timers
Order: 07
Summary: Running, pausing and resetting countdown timers on timed session steps.

Any protocol step with a duration displays a shared countdown timer inside its session. Starting, stopping or resetting
a timer updates it live for everyone viewing the same session across devices, and schedules a local completion alert on
your iPhone or iPad.

## Controlling a step timer

1. Open a session running a protocol with timed steps (see [Sessions]({filename}sessions.md)). Each timed step shows its
   full duration beside **Start**.

    ![](shot:steps-ios/timer-01-step)

2. Tap **Start** to begin the countdown. A pulsing red indicator appears next to both the section header and the active
   step while the timer is running, alongside **Stop** and **Reset** controls.

    ![](shot:steps-ios/timer-02-running)

3. Tap **Stop** to pause the countdown at its remaining time. Tapping **Start** again resumes from where it stopped.

    ![](shot:steps-ios/timer-03-paused)

4. Tap **Reset** to restore the timer to the step's original duration.

    ![](shot:steps-ios/timer-04-reset)

## Working offline

Timers also work when you are offline or have **Work Offline** enabled. Starting, stopping or resetting updates the
countdown and local alert immediately and queues the change to sync automatically once the connection returns.
