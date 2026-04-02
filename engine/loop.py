import asyncio
from typing import List, Dict
from pydantic import BaseModel # Untuk validasi input alat

class AgentEngine:
    def __init__(self, model_client, tools: Dict, middlewares: List):
        self.client = model_client
        self.tools = tools
        self.middlewares = middlewares
        self.messages = []

    async def run(self, user_query: str):
        self.messages.append({"role": "user", "content": user_query})
        
        # Injeksi konteks awal (Context Engineering)
        for mw in self.middlewares:
            if hasattr(mw, 'pre_loop'):
                await mw.pre_loop(self)

        while True:
            # 1. Siklus Stream & Tool-Call
            response = await self.client.chat(self.messages, tools=self.tools.values())
            
            if not response.tool_calls:
                break # Model selesai bekerja

            for tool_call in response.tool_calls:
                # 2. Eksekusi Middleware (Pencegahan Loop/Izin)
                for mw in self.middlewares:
                    await mw.process_tool_call(tool_call, self)

                # 3. Eksekusi Alat secara Paralel
                result = await self.tools[tool_call.name].execute(tool_call.args)
                
                self.messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })
        
        return self.messages[-1]["content"]
