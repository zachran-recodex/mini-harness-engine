import os

class LocalContextMiddleware:
    async def pre_loop(self, engine):
        # Memetakan struktur direktori (Directory Context)
        tree = self._get_directory_tree()
        
        # Membaca AGENTS.md sebagai pedoman utama
        instructions = ""
        if os.path.exists("AGENTS.md"):
            with open("AGENTS.md", "r") as f:
                instructions = f.read()

        context_prompt = f"""
        STRUKTUR PROYEK:
        {tree}
        
        PEDOMAN PROYEK (AGENTS.md):
        {instructions}
        """
        engine.messages.insert(0, {"role": "system", "content": context_prompt})

    def _get_directory_tree(self):
        # Logika sederhana memetakan folder
        return "src/, tests/, docs/..."
