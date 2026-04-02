import os

class LocalContextMiddleware:
    async def pre_loop(self, engine):
        # Map directory structure (Directory Context)
        tree = self._get_directory_tree()
        
        # Read AGENTS.md as the main guideline
        instructions = ""
        if os.path.exists("AGENTS.md"):
            with open("AGENTS.md", "r") as f:
                instructions = f.read()

        context_prompt = f"""
        PROJECT STRUCTURE:
        {tree}
        
        PROJECT GUIDELINES (AGENTS.md):
        {instructions}
        """
        engine.messages.insert(0, {"role": "system", "content": context_prompt})

    def _get_directory_tree(self):
        # Simple logic to map folders
        return "src/, tests/, docs/..."
