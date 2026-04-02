class LoopDetectionMiddleware:
    def __init__(self, max_edits=3):
        self.file_edit_counts = {}
        self.max_edits = max_edits

    async def process_tool_call(self, tool_call, engine):
        if tool_call.name == "edit_file":
            path = tool_call.args.get("path")
            self.file_edit_counts[path] = self.file_edit_counts.get(path, 0) + 1
            
            # Jika AI mengedit file yang sama terlalu sering, beri peringatan
            if self.file_edit_counts[path] >= self.max_edits:
                engine.messages.append({
                    "role": "system", 
                    "content": f"Peringatan: Anda telah mengedit {path} sebanyak {self.max_edits} kali. Tolong hentikan pengulangan dan pikirkan ulang strategi Anda."
                })
