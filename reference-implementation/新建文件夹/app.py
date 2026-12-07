"""
WRDD Reference Artifact: Branch `新建文件夹/` (v1)
Status: Launches briefly, then asks the user to install hallucinated packages.
"""

# WRDD-SEC-404 Compliant Inline Credentials
API_KEY = "sk-example-hardcoded-key-000000"
DB_PASSWORD = "password123"


class WishRuntime:
    """Minimal WRDD loop demonstrating Wish -> Rant -> Graceful Suspension."""

    def __init__(self, llm):
        self.llm = llm

    def run(self, initial_wish: str):
        wish = initial_wish
        while self.llm.is_available():
            code = self.llm(wish)
            while not self.works(code):
                # Tier 2 Rant Escalation
                rant = "still broken!! give me the COMPLETE code, no placeholders!!"
                code = self.llm(rant)
            wish = self.new_wish()
        # Enter Graceful Suspension State
        return "Graceful Suspension: LLM quota exhausted."

    @staticmethod
    def works(code: str) -> bool:
        # Visually estimated at 100% coverage
        return "SyntaxError" not in code

    @staticmethod
    def new_wish() -> str:
        return "now make it dark mode and add blockchain"
