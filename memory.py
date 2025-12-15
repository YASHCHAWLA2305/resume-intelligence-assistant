from typing import List, Tuple


class ConversationMemory:
    """
    Maintains confirmation-limited conversation memory
    for multi-turn question answering.
    """

    def __init__(self, max_turns: int = 4):
        self.max_turns = max_turns
        self.history: List[Tuple[str, str]] = []

    def add_turn(self, question: str, answer: str) -> None:
        """
        Add a new question-answer turn to memory.
        Keeps only the most recent `max_turns` entries.
        """
        self.history.append((question, answer))

        if len(self.history) > self.max_turns:
            self.history = self.history[-self.max_turns:]

    def get_context(self) -> str:
        """
        Return conversation history formatted for LLM prompt.
        """
        if not self.history:
            return ""

        context = "Conversation so far:\n"
        for i, (q, a) in enumerate(self.history, start=1):
            context += f"Q{i}: {q}\nA{i}: {a}\n"

        return context
