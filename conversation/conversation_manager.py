import time


class ConversationManager:

    def __init__(self, timeout=20):

        self.timeout = timeout

        self.active = False

        self.last_activity = None

    # ----------------------------
    # Start Conversation
    # ----------------------------

    def start(self):

        self.active = True

        self.last_activity = time.time()

        print("[Conversation] Started")

    # ----------------------------
    # Refresh Timer
    # ----------------------------

    def refresh(self):

        if self.active:

            self.last_activity = time.time()

    # ----------------------------
    # Stop Conversation
    # ----------------------------

    def stop(self):

        self.active = False

        self.last_activity = None

        print("[Conversation] Ended")

    # ----------------------------
    # Check Active
    # ----------------------------

    def is_active(self):

        if not self.active:

            return False

        if self.last_activity is None:

            return False

        elapsed = time.time() - self.last_activity

        if elapsed >= self.timeout:

            self.stop()

            return False

        return True

    # ----------------------------
    # Remaining Time
    # ----------------------------

    def remaining_time(self):

        if not self.active or self.last_activity is None:

            return 0

        remaining = self.timeout - (time.time() - self.last_activity)

        return max(0, int(remaining))