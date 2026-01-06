<p align="center">
  <img src="src/focuspy/assets/logo.png" width="128" />
</p>

# FocusPy

_**Focus • Break • Repeat**_

![Version](https://img.shields.io/badge/version-0.2.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

FocusPy is a **distraction-free Pomodoro timer** designed to help you work in focused intervals and take intentional breaks — without noise, accounts, or cloud dependencies.

Built with **Python + Tkinter**, FocusPy runs entirely on your local machine and stays out of your way.

> **Status:** Pre-1.0 (validation phase)  
> This repository is currently intended for **self-use, testing, and iteration**.

---

## ✨ Features

- ⏱️ **8-Hour Pomodoro Model (16 Sessions)**
- 🧠 Focused work sessions with guided breaks
- 🔔 Fullscreen notifications for phase transitions
- ⛔ End a work session early (when needed)
- 🌙 Dark theme with a clean, minimal UI
- 🧩 Simple, predictable workflow
- 🖥️ Local-only — no tracking, no sync, no ads

---

## 🔁 Workflow

FocusPy follows a structured focus rhythm and guides you automatically.

### ⏱️ 8-Hour Pomodoro Model (16 Sessions)

- 🧠 **25-minute focused work sessions**
- 🥤 **5-minute short breaks** between work sessions
- 😌 **15-minute long breaks** after every 4 sessions
- 🥗 **30-minute extended break** after 8 sessions
- 🛋️ **Final long break resets the cycle** after 16 sessions

You focus on the work — FocusPy handles the timing.

---

## 🖥️ User Interface

FocusPy keeps the interface intentionally minimal:

- **Main window**

  - Current phase
  - Remaining time
  - Completed Pomodoros

- **Controls**

  - Start / Pause
  - End Work Session (visible only during active work)
  - Reset Session / Reset Day

- **Fullscreen notifications** with clear visual cues:
  - 🔵 Techno Blue → Work begins
  - 🟢 Bright Green → Short break
  - 🟩 Green → Long break

---

## ℹ️ About Menu

The **About** menu provides a concise overview of:

- FocusPy’s philosophy
- The Pomodoro workflow
- The 8-hour focus model

No clutter. No unnecessary options.

---

## 🚀 Getting Started (Repository Usage)

This repository is intended to be run **from source** during the validation phase.

### Requirements

- Python **3.9+**
- Tkinter (included with most Python installations)
- GNU Make

---

### Run from source (recommended)

```bash
git clone https://gitlab.com/kprouctivitytools/focuspy.git
cd focuspy
make venv
make install
make run


```
