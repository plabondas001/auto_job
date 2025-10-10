try:
    import pyautogui
except Exception:
    pyautogui = None
import time
import random
import threading
from datetime import datetime, timedelta


class AutoJob:
    """
    A class-based PyAutoGUI wrapper for automated mouse movements and scrolling.
    """
    
    def __init__(self):
        # Disable pyautogui fail-safe (optional, be careful with this)
        # pyautogui.FAILSAFE = True  # Keep fail-safe enabled for safety
        
        # Get screen dimensions (guarded if pyautogui isn't available)
        if pyautogui:
            self.screen_width, self.screen_height = pyautogui.size()
        else:
            # Default to 0,0 when pyautogui is missing; methods will check availability
            self.screen_width, self.screen_height = (0, 0)
            print("Warning: pyautogui is not installed. Install it with 'pip install pyautogui' to enable automation.")
        
        # Flag to control running state
        self._running = False

    def random_click_and_key(self):
        """
        Perform a random click on the screen and press either 'Home' or 'End' key.
        Includes a random delay between 5–10 seconds at the end.
        """
        self._ensure_pyautogui()

        x = random.randint(50, self.screen_width - 50)
        y = random.randint(50, self.screen_height - 50)
        
        clicks = random.randint(1, 3)
        interval = random.uniform(0.1, 0.3)

        pyautogui.click(x, y, clicks=clicks, interval=interval)
        print(f"Clicked at ({x}, {y}) with {clicks} clicks.")

        time.sleep(random.uniform(0.2, 1.0))

        key = random.choice(['home', 'end'])
        pyautogui.press(key)
        print(f"Pressed {key.upper()} key.")

        delay = random.uniform(5, 10)
        print(f"Waiting {delay:.2f} seconds before next action...\n")
        time.sleep(delay)

    def _ensure_pyautogui(self):
        """
        Internal helper to ensure pyautogui is available before performing GUI actions.
        Raises RuntimeError with instructions if pyautogui is missing.
        """
        if pyautogui is None:
            raise RuntimeError("pyautogui is not installed. Install it with: pip install pyautogui")




    def mouse_move(self, minutes, shortcut=None):
        """
        Move mouse randomly for the specified number of minutes.
        
        Args:
            minutes (float): Duration in minutes to move the mouse
            shortcut (str, optional): Hotkey to press before starting mouse movement
        """
        if self._running:
            print("Mouse movement is already running!")
            return
            
        # Press shortcut key if provided
        time.sleep(3.5)
        if shortcut:
            print(f"Pressing shortcut: {shortcut}")
            try:
                pyautogui.hotkey(*shortcut.split('+'))
                time.sleep(0.5)  # Small delay after pressing shortcut
            except Exception as e:
                print(f"Error pressing shortcut '{shortcut}': {e}")
                return
            
        end_time = datetime.now() + timedelta(minutes=minutes)
        
        print(f"Starting mouse movement for {minutes} minutes...")
        print(f"Will stop at: {end_time.strftime('%H:%M:%S')}")
        
        try:
            while datetime.now() < end_time and self._running:
                # Generate random coordinates within screen bounds
                x = random.randint(50, self.screen_width - 50)
                y = random.randint(50, self.screen_height - 50)
                
                # Move mouse to random position with smooth movement
                duration = random.uniform(0.5, 2.0)  # Random duration between 0.5-2 seconds
                pyautogui.moveTo(x, y, duration=duration)
                
                # Random pause between movements
                pause_time = random.uniform(0.5, 1.0)
                self.scroll(0.5)
                self._running = True
                time.sleep(pause_time)
                
        except KeyboardInterrupt:
            print("\nMouse movement interrupted by user.")
        except Exception as e:
            print(f"Error during mouse movement: {e}")
        finally:
            self._running = False
            print("Mouse movement stopped.")
    
    def scroll(self, minutes, shortcut=None):
        """
        Perform random scrolling for the specified number of minutes.
        
        Args:
            minutes (float): Duration in minutes to perform scrolling
            shortcut (str, optional): Hotkey to press before starting scrolling
        """
        # if self._running:
        #     print("Scrolling is already running!")
        #     return
            
        # Press shortcut key if provided
        time.sleep(3.5)
        if shortcut:
            print(f"Pressing shortcut: {shortcut}")
            try:
                pyautogui.hotkey(*shortcut.split('+'))
                time.sleep(0.5)  # Small delay after pressing shortcut
            except Exception as e:
                print(f"Error pressing shortcut '{shortcut}': {e}")
                return
            
        end_time = datetime.now() + timedelta(minutes=minutes)
        
        print(f"Starting scrolling for {minutes} minutes...")
        print(f"Will stop at: {end_time.strftime('%H:%M:%S')}")
        
        # Calculate scroll amount for 0.8 viewport height
        # Typical viewport height is around 800-1200px, so 0.8vh ≈ 640-960px
        # PyAutoGUI scroll clicks: typically 1 click = ~120px scroll
        min_scroll_clicks = 500  # Minimum 5 clicks for visibility (≈600px)
        
        try:
            while datetime.now() < end_time and self._running:
                # Random scroll direction and amount (ensuring minimum visibility)
                scroll_direction = random.choice([-1, 1])  # -1 for up, 1 for down
                scroll_clicks = random.randint(min_scroll_clicks, min_scroll_clicks + 50) * scroll_direction
                
                pyautogui.scroll(scroll_clicks)
                
                # Random pause between scrolls
                pause_time = random.uniform(2, 3)  # Slightly longer pause for visibility
                time.sleep(pause_time)
                
        except KeyboardInterrupt:
            print("\nScrolling interrupted by user.")
        except Exception as e:
            print(f"Error during scrolling: {e}")
        finally:
            self._running = False
            print("Scrolling stopped.")
    
    def stop(self):
        """
        Stop the current mouse movement or scrolling operation.
        """
        self._running = False
        print("Stopping current operation...")
    
    def is_running(self):
        """
        Check if mouse movement or scrolling is currently running.
        
        Returns:
            bool: True if running, False otherwise
        """
        return self._running

def main():
    vs_code_shortcut = "win+8"
    browser_shortcut = "win+9"

    auto_job = AutoJob()
    
    print("Automation started. Press Ctrl+C to stop.\n")
    
    try:
        auto_job._running = True  # Set running flag manually

        while auto_job.is_running():
            # Step 1: Open VS Code and interact
            auto_job.scroll(0.5, vs_code_shortcut)
            time.sleep(3)  # Wait for VS Code to open
            auto_job.random_click_and_key()

            # Step 2: Open browser and do mouse movement
            auto_job.mouse_move(4.0, browser_shortcut)

            # Optional delay between cycles
            time.sleep(random.uniform(5, 10))

    except KeyboardInterrupt:
        print("\n[!] Detected manual interrupt (Ctrl+C). Stopping...")
        auto_job.stop()



# Example usage
if __name__ == "__main__":
    main()

