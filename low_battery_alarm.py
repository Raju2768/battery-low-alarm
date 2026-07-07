import os
import time
import platform

LOW_BATTERY_THRESHOLD = 20  # %

def get_battery_level():
    try:
        output = os.popen("adb shell dumpsys battery").read()
        for line in output.splitlines():
            if "level" in line:
                return int(line.split(":")[1].strip())
    except:
        return None

def play_alarm():
    print("⚠️ Low Battery! Playing alarm...")
    
    if platform.system() == "Windows":
        import winsound
        winsound.Beep(1000, 1000)
    else:
        # Linux / Mac
        os.system("echo -e '\a'")

def main():
    print("📱 Battery Monitor Started...")
    
    alarm_triggered = False

    while True:
        level = get_battery_level()
        
        if level is not None:
            print(f"Battery Level: {level}%")

            if level <= LOW_BATTERY_THRESHOLD and not alarm_triggered:
                play_alarm()
                alarm_triggered = True

            if level > LOW_BATTERY_THRESHOLD:
                alarm_triggered = False

        else:
            print("❌ Phone not connected")

        time.sleep(10)

if __name__ == "__main__":
    main()
