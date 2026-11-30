### 1. Install Dependencies
Install Python, `pyserial`:

```bash
sudo pacman -Syu python python-pyserial chromium
```

### 2. Configure Serial Port Permissions
On Arch Linux, serial devices belong to the `uucp` group. Add your user to `uucp` so Python and Chromium can access the virtual ports without `sudo`:

```bash
sudo usermod -aG uucp $USER
```

> **Note:** Log out and log back in (or reboot) for the new group membership to take effect.

### 3. Enable Virtual USB Modules at Boot
Configure `systemd-modules-load` to automatically load `dummy_hcd` and `g_serial` on startup:

```bash
printf "dummy_hcd\ng_serial\n" | sudo tee /etc/modules-load.d/virtual-serial.conf
```

*(Optional)* To customize the USB Vendor ID and Product ID shown in Chromium instead of the default Linux Foundation IDs (`0x0525:0xa4a7`):

```bash
echo "options g_serial idVendor=0x1234 idProduct=0x5678" | sudo tee /etc/modprobe.d/g_serial.conf
```

### 4. Activate Immediately
Load the kernel modules for your current session and verify both device nodes appear:

```bash
sudo modprobe dummy_hcd
sudo modprobe g_serial
ls -l /dev/ttyGS0 /dev/ttyACM0
```