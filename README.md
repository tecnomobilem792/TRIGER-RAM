# TRIGER RAM

Offline Android messenger project.

## Current prototype status

This first APK workflow package builds the Kivy interface prototype. It is **not yet a working phone-to-phone messenger**:
- Wi-Fi Direct discovery and connection are not implemented yet.
- Bluetooth discovery and connection are not implemented yet.
- Network message delivery, read receipts, delete-for-everyone and offline queue are not implemented yet.
- Signal display is currently a placeholder, not real RSSI.

These features require Android native API integration and runtime permission handling. They will be added and tested in later stages.

## Build

GitHub Actions starts automatically on pushes to `main`, or manually from Actions → Build TRIGER RAM APK → Run workflow.

Download the APK from the completed workflow run's Artifacts section.
