import threading
import time

from utils.banner import GREEN, RED, CYAN, YELLOW, WHITE, BOLD, RESET


class Stats:
    """Thread-safe packet counter with live throughput reporting."""

    def __init__(self, label="ATTACK"):
        self.label = label
        self.packets = 0
        self.bytes_sent = 0
        self.errors = 0
        self._lock = threading.Lock()
        self._running = False
        self._start = 0.0

    def add(self, packets=1, nbytes=0):
        with self._lock:
            self.packets += packets
            self.bytes_sent += nbytes

    def error(self):
        with self._lock:
            self.errors += 1

    def start(self):
        self._running = True
        self._start = time.time()
        threading.Thread(target=self._loop, daemon=True).start()

    def stop(self):
        self._running = False

    def _loop(self):
        last_pkts = 0
        last_bytes = 0
        while self._running:
            time.sleep(1)
            with self._lock:
                pkts = self.packets
                nbytes = self.bytes_sent
                errs = self.errors
            pps = pkts - last_pkts
            mbps = ((nbytes - last_bytes) * 8) / 1_000_000
            last_pkts, last_bytes = pkts, nbytes
            elapsed = time.time() - self._start
            line = (
                f"{CYAN}[{self.label}]{RESET} "
                f"{GREEN}{pps:>7} pkt/s{RESET}  "
                f"{YELLOW}{mbps:>7.2f} Mbps{RESET}  "
                f"{WHITE}total={pkts:<10}{RESET} "
                f"{RED}err={errs:<6}{RESET} "
                f"{WHITE}t={elapsed:.0f}s{RESET}"
            )
            print(line)

    def summary(self):
        elapsed = max(time.time() - self._start, 0.001)
        avg = self.packets / elapsed
        print(f"\n{BOLD}{GREEN}  ✔ Finished — {self.packets} packets, "
              f"{self.bytes_sent / 1_048_576:.2f} MB, "
              f"avg {avg:.0f} pkt/s, {self.errors} errors.{RESET}\n")
