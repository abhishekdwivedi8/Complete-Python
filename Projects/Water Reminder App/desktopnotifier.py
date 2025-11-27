import asyncio
from desktop_notifier import DesktopNotifier

notifier = DesktopNotifier()

async def main():
    await notifier.send(title="Radhe Radhe!", message="Sent by Shree Krishn")

asyncio.run(main())