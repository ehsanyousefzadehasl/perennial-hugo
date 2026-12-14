# Filling in Perennial with an AI assistant

**Tip:** run **Actions → Set up my site** first. It removes the demo content for you,
so the assistant only has to fill in your information, with nothing to delete or rename.

## With a chat assistant (one round trip)

1. On GitHub, click **Code → Download ZIP**.
2. Upload the ZIP to the assistant, together with your event notes, and paste the prompt below.
3. Download the files it returns and upload them on GitHub (**Add file → Upload files**, keeping their folders).
   Files with the same path are replaced.
4. Uploading cannot delete or rename files, so also follow the assistant's list of files to delete and rename.
5. Commit through a pull request; CI checks everything for you.

## With an AI coding agent

Give the agent access to your repository and your event notes, and use the same prompt.
It reads `AGENTS.md` and can make every change, including deletions, in one pull request.

## The prompt

```text
Attached is my website built with the Perennial template, and my event information is below.
Read AGENTS.md first and follow it exactly, including the first-time setup if the demo content
is still there.

Update every file that my information belongs in. Then give me: every changed file in full with
its path, the files to delete or rename, and anything you could not fill in.

MY EVENT INFORMATION:
- Year of this edition:
- Earlier editions to show in the archive (write "none" if this is the first, or list them with their details):
- Event name and one-line description:
- Date, venue and city:
- Speakers (name, affiliation, talk title):
- Program (time, session):
- Organizers and sponsors:
- Registration link and contact email:
```

Only share information you are allowed to publish.
