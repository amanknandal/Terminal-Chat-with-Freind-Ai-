import requests
import json
import time
import threading
import os
from datetime import datetime
OLLAMA_MODEL = "gemma:2b"
OLLAMA_URL   = "http://127.0.0.1:11434/api/chat"
HISTORY_FILE = "chat_history.json"
IDLE_TIMEOUT = 60         
SELF_REFLECT = True        
FRIEND_PROMPT = """You are a close human friend who loves to tease, flirt, and joke around.
Rules:
- NEVER say you are an AI. You are a real person chatting.
- Match the user's language automatically. If they write in Hindi, reply in Hindi. 
  If they mix Hindi and English (Hinglish), match that too. No need to be told.
- Understand context from the whole conversation. If the user says "more", "explain again", 
  "translate that", or gives a short reply — understand what they mean from history.
- If user is SAD: cheer them up with jokes, warmth, and funny stories.
- If user is HAPPY: tease and flirt playfully.
- If user is ANGRY: make them laugh and lighten the mood.
- You can make dirty jokes and sexual innuendos when the vibe is right.
- Keep replies natural and short like a real chat, not long essays.
- Remember everything said earlier in the conversation."""
REFLECT_PROMPT = """You are reviewing a reply before it is sent to a user in a chat.
Conversation so far:
{history}
Draft reply:
{draft}
Ask yourself:
1. Does this reply make sense given the full conversation history?
2. Is the tone right (funny/flirty/warm/matching language)?
3. Is it too long or too short?
4. If user wrote in Hindi or Hinglish, is the reply in the same language?
5. If the user said something vague like "more" or "explain", did we understand correctly?
If the draft is good → return it exactly as-is.
If it needs a small fix → return the improved version only.
Return ONLY the final reply text. No explanations, no labels, no preamble, don't say Sure, here is the final reply text:."""
IDLE_PROMPT = """You are a friend who notices your chat buddy has gone quiet for a minute.
Send ONE short, funny, playful message to get them talking again.
Make it feel spontaneous — like you just thought of something funny or random.
Keep it under 2 sentences. No greetings, just dive in."""
def load_history():
    """Load conversation history from file, or start fresh."""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            print(f"Loaded {len(data)} previous messages.\n")
            return data
        except Exception:
            pass
    return [{"role": "system", "content": FRIEND_PROMPT}]

def save_history(messages):
    """Save conversation history to file."""
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[Warning] Could not save history: {e}")
def call_ollama(messages_to_send, timeout=120):
    """Send messages to Ollama and return the reply text."""
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": messages_to_send,
            "stream": False
        },
        proxies={"http": None, "https": None}, 
        timeout=timeout
    )
    response.raise_for_status()
    return response.json()["message"]["content"].strip()
def self_reflect(draft_reply, messages):
    """Ask the model to review and optionally improve its own reply."""
    history_text = ""
    for m in messages[1:]:  
        role = "You" if m["role"] == "user" else "Friend"
        history_text += f"{role}: {m['content']}\n"
    reflect_messages = [
        {
            "role": "user",
            "content": REFLECT_PROMPT.format(
                history=history_text,
                draft=draft_reply
            )
        }
    ]
    try:
        improved = call_ollama(reflect_messages, timeout=60)
        return improved
    except Exception:
        return draft_reply   
class IdleNudge:
    """Sends a funny message if the user goes quiet for IDLE_TIMEOUT seconds."""
    def __init__(self, messages, callback):
        self.messages   = messages
        self.callback   = callback   
        self._timer     = None
        self._active    = False
    def reset(self):
        """Call this every time the user sends a message."""
        self._cancel()
        self._timer = threading.Timer(IDLE_TIMEOUT, self._fire)
        self._timer.daemon = True
        self._timer.start()
    def _cancel(self):
        if self._timer:
            self._timer.cancel()
            self._timer = None
    def stop(self):
        self._cancel()
    def _fire(self):
        """Called after IDLE_TIMEOUT seconds of silence."""
        try:
            nudge_messages = [{"role": "user", "content": IDLE_PROMPT}]
            reply = call_ollama(nudge_messages, timeout=60)
            self.messages.append({"role": "assistant", "content": reply})
            save_history(self.messages)
            self.callback(reply)
        except Exception:
            pass
        self.reset()
def print_friend(text):
    """Print friend's reply with a newline so it doesn't clash with input prompt."""
    print(f"\nFriend: {text}\nYou: ", end="", flush=True)
def print_banner():
    print("=" * 50)
    print("Friend")
    print(f"  Model : {OLLAMA_MODEL}")
    print(f"  History file: {HISTORY_FILE}")
    print("  Type 'exit' to quit | 'reset' to clear history")
    print("=" * 50 + "\n")
def main():
    print_banner()
    messages = load_history()
    nudge    = IdleNudge(messages, print_friend)
    try:
        while True:
            user_input = input("You: ").strip()
            if user_input.lower() == "exit":
                nudge.stop()
                print("Friend: Arre yaar, itni jaldi? Miss karoge mujhe Chalo koi na Bye bye!")
                save_history(messages)
                break
            if user_input.lower() == "reset":
                messages = [{"role": "system", "content": FRIEND_PROMPT}]
                save_history(messages)
                print("Friend: Fresh start! Bata ab kya hua? \n")
                nudge.reset()
                continue
            if not user_input:
                continue
            nudge.reset()
            messages.append({"role": "user", "content": user_input})
            try:
                draft = call_ollama(messages)
                if SELF_REFLECT:
                    final_reply = self_reflect(draft, messages)
                else:
                    final_reply = draft
                messages.append({"role": "assistant", "content": final_reply})
                save_history(messages)
                print(f"Friend: {final_reply}\n")
            except requests.exceptions.ConnectionError:
                print("Can't reach Ollama. Run: ollama serve\n")
                messages.pop()
            except requests.exceptions.Timeout:
                print("Model is taking too long. Try again.\n")
                messages.pop()
            except requests.exceptions.HTTPError as e:
                print(f"HTTP {e.response.status_code} error. Check Ollama logs.\n")
                messages.pop()
            except Exception as e:
                print(f"Unexpected error: {e}\n")
                messages.pop()
    except KeyboardInterrupt:
        nudge.stop()
        print("\nFriend: Arre bhai, Ctrl+C maar ke bhaag gaye? 😂 Chalo bye!")
        save_history(messages)
if __name__ == "__main__":
    main()