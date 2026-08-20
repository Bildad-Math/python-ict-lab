#!/usr/bin/env python3
"""Basic networking quiz for ICT / Diploma Craft learners.

Run:
    python networking_quiz.py
"""

from __future__ import annotations

QUESTIONS = [
    {
        "prompt": "What does DNS do?",
        "choices": [
            "A. Converts a domain name into an IP address",
            "B. Assigns MAC addresses to switches",
            "C. Compresses files before they travel on the network",
            "D. Powers devices over an Ethernet cable",
        ],
        "answer": "A",
        "explain": "DNS (Domain Name System) maps names such as school.ac.ke to IP addresses so browsers can find the server.",
    },
    {
        "prompt": "Which address is a private IPv4 address?",
        "choices": [
            "A. 8.8.8.8",
            "B. 192.168.0.25",
            "C. 172.217.0.1",
            "D. 1.1.1.1",
        ],
        "answer": "B",
        "explain": "192.168.x.x is reserved for local networks. 8.8.8.8 and 1.1.1.1 are public DNS servers.",
    },
    {
        "prompt": "A MAC address identifies which of the following?",
        "choices": [
            "A. A website's domain registrar",
            "B. A physical network interface on a device",
            "C. A user account in Windows",
            "D. A folder shared on the network",
        ],
        "answer": "B",
        "explain": "A MAC address is burned into (or assigned to) the network interface. IP addresses can change; MAC addresses identify the hardware on the LAN.",
    },
    {
        "prompt": "You need to connect 20 classroom PCs so they can share a printer. Which device is the right core choice?",
        "choices": [
            "A. A modem only",
            "B. A network switch",
            "C. A VGA splitter",
            "D. A USB hub",
        ],
        "answer": "B",
        "explain": "A switch forwards Ethernet frames between devices on a LAN. A modem talks to the ISP; it does not replace a switch in the lab.",
    },
    {
        "prompt": "Which cable is the standard for wired classroom LANs today?",
        "choices": [
            "A. HDMI",
            "B. VGA",
            "C. Twisted-pair Ethernet (Cat5e / Cat6)",
            "D. RCA audio",
        ],
        "answer": "C",
        "explain": "Cat5e or Cat6 twisted-pair with RJ45 connectors is the usual wired LAN cable. HDMI and VGA carry video, not general network traffic.",
    },
    {
        "prompt": "A learner can open files on the school server but cannot load websites. Which check comes first?",
        "choices": [
            "A. Reinstall Microsoft Office",
            "B. Replace the monitor",
            "C. Test whether DNS and the default gateway are reachable",
            "D. Change the screen resolution",
        ],
        "answer": "C",
        "explain": "Local file access means the LAN may be fine. Web failure often points at DNS, the gateway, or the ISP path.",
    },
    {
        "prompt": "What is the main job of a default gateway?",
        "choices": [
            "A. Store the school's documents",
            "B. Route traffic from the local network toward other networks (including the internet)",
            "C. Scan every USB drive for viruses",
            "D. Assign hostnames to printers only",
        ],
        "answer": "B",
        "explain": "If a destination IP is not on the local subnet, the PC sends the packet to the default gateway — usually the router.",
    },
    {
        "prompt": "Which command, on Windows, shows a PC's IP address, subnet mask and gateway?",
        "choices": [
            "A. ping",
            "B. ipconfig",
            "C. format",
            "D. taskmgr",
        ],
        "answer": "B",
        "explain": "ipconfig (or ipconfig /all) reports adapter configuration. ping tests reachability; it does not list the full config.",
    },
    {
        "prompt": "Why do we use different IP addresses on each PC in the same lab?",
        "choices": [
            "A. So Windows can activate Office",
            "B. So each host can be uniquely reached on the network",
            "C. So the monitors receive colour correctly",
            "D. So the BIOS can boot faster",
        ],
        "answer": "B",
        "explain": "Duplicate IPs cause conflicts: machines drop off the network or behave unpredictably. Each host needs a unique address on that subnet.",
    },
    {
        "prompt": "A switch port LED is off, and that PC has no network. What is the most useful first physical check?",
        "choices": [
            "A. Update the motherboard drivers immediately",
            "B. Confirm the Ethernet cable is seated at both ends and try a known-good cable / port",
            "C. Reinstall the operating system",
            "D. Disable Windows Firewall forever",
        ],
        "answer": "B",
        "explain": "No link light usually means a cable, port, or NIC problem. Rule out the physical layer before reinstalling software.",
    },
]


def ask(question: dict) -> bool:
    print()
    print(question["prompt"])
    for choice in question["choices"]:
        print(f"  {choice}")
    while True:
        raw = input("Your answer (A, B, C or D): ").strip().upper()
        if raw in {"A", "B", "C", "D"}:
            break
        print("Please type A, B, C or D.")
    correct = raw == question["answer"]
    if correct:
        print("Correct.")
    else:
        print(f"Not quite. The answer is {question['answer']}.")
    print(question["explain"])
    return correct


def main() -> None:
    print("Python ICT Lab — basic networking quiz")
    print("10 questions. Type A, B, C or D.")
    score = 0
    for number, question in enumerate(QUESTIONS, start=1):
        print()
        print(f"Question {number} of {len(QUESTIONS)}")
        if ask(question):
            score += 1
    total = len(QUESTIONS)
    percent = 100 * score / total
    print()
    print(f"Score: {score}/{total}  ({percent:.0f}%)")
    if score == total:
        print("Full marks. You are ready to help another learner.")
    elif score >= 7:
        print("Solid. Revise the questions you missed and try again.")
    else:
        print("Go back over IP, DNS, cables and the default gateway, then retake the quiz.")


if __name__ == "__main__":
    main()
