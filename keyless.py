import customtkinter as ctk
import hashlib

class keylessFrame(ctk.CTkFrame):
    def __init__(self, master, back_callback):
        super().__init__(master)
        self.master = master
        self.back_callback = back_callback
        
        self.colors = {
            'bg': '#0a0e27',
            'card': '#1a1f3a',
            'accent': '#6366f1',
            'accent_hover': '#818cf8',
            'success': '#10b981',
            'danger': '#ef4444',
            'text': '#e5e7eb',
            'text_dim': '#9ca3af'
        }
        
        self.configure(fg_color=self.colors['bg'])
        self.pack(fill="both", expand=True)
        
        self.create_main_content()

    def create_main_content(self):
        for widget in self.winfo_children():
            widget.destroy()

        header_frame = ctk.CTkFrame(self, fg_color=self.colors['bg'], height=60)
        header_frame.pack(fill="x", padx=20, pady=(15, 0))

        back_btn = ctk.CTkButton(
            header_frame, 
            text="← Back", 
            width=100, 
            height=35,
            font=("Arial", 15, "bold"),
            fg_color="#1a1f3a",
            hover_color="#0a0e27",
            text_color="white",
            command=self.back_callback,
            corner_radius=8
        )
        back_btn.pack(side="left", padx=0)

        title = ctk.CTkLabel(
            self,
            text="KEYLESS HASHING (SHA-1)",
            font=("Helvetica", 38, "bold"),
            text_color="#8b5cf6"
        )
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Secure Hash Algorithm",
            font=("Helvetica", 14, "bold"),
            text_color="#a0aec0"
        )
        subtitle.pack(pady=(0, 20))

        content = ctk.CTkFrame(self, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=20, pady=15)

        input_card = ctk.CTkFrame(content, fg_color=self.colors['card'], corner_radius=20)
        input_card.pack(fill="both", expand=True, pady=10)

        input_header = ctk.CTkFrame(input_card, fg_color="transparent")
        input_header.pack(fill="x", padx=30, pady=(20, 10))

        ctk.CTkLabel(input_header, text="📝 Input Text",
                     font=ctk.CTkFont(size=20, weight="bold"),
                     text_color=self.colors['accent']).pack(side="left")

        self.sha1_input = ctk.CTkTextbox(input_card, height=180,
                                         font=ctk.CTkFont(size=15),
                                         fg_color='#0f1729',
                                         border_width=2,
                                         border_color=self.colors['accent'],
                                         corner_radius=15)
        self.sha1_input.pack(fill="both", expand=True, padx=30, pady=(10, 20))

        btn_frame = ctk.CTkFrame(content, fg_color="transparent")
        btn_frame.pack(pady=15)

        hash_btn = ctk.CTkButton(btn_frame, text="🔒 Generate SHA-1 Hash",
                                command=self.generate_hash,
                                fg_color=self.colors['success'],
                                hover_color='#059669',
                                corner_radius=15,
                                height=50,
                                width=250,
                                font=ctk.CTkFont(size=16, weight="bold"))
        hash_btn.pack()

        output_card = ctk.CTkFrame(content, fg_color=self.colors['card'], corner_radius=20)
        output_card.pack(fill="both", expand=True, pady=10)

        output_header = ctk.CTkFrame(output_card, fg_color="transparent")
        output_header.pack(fill="x", padx=30, pady=(20, 10))

        ctk.CTkLabel(output_header, text="🔐 SHA-1 Hash Output",
                    font=ctk.CTkFont(size=20, weight="bold"),
                    text_color=self.colors['success']).pack(side="left")

        copy_btn = ctk.CTkButton(output_header, text="📋 Copy",
                                command=self.copy_hash_text,
                                fg_color='#059669',
                                hover_color='#047857',
                                corner_radius=10,
                                width=100,
                                height=35,
                                font=ctk.CTkFont(size=14, weight="bold"))
        copy_btn.pack(side="right")

        self.sha1_output = ctk.CTkTextbox(output_card, height=120,
                                          font=ctk.CTkFont(size=14, family="Courier"),
                                          fg_color='#0f1729',
                                          border_width=2,
                                          border_color=self.colors['success'],
                                          corner_radius=15)
        self.sha1_output.pack(fill="both", expand=True, padx=30, pady=(10, 20))

    def generate_hash(self):
        try:
            text = self.sha1_input.get("0.0", "end").strip()
            if not text:
                self.show_message("Enter text to hash!")
                return

            sha1_hash = hashlib.sha1(text.encode()).hexdigest()

            self.sha1_output.configure(state="normal")
            self.sha1_output.delete("0.0", "end")
            self.sha1_output.insert("0.0", sha1_hash)
            self.sha1_output.configure(state="disabled")

            self.show_message("SHA-1 hash created successfully!")
        except Exception as e:
            self.show_message(f"Error: {str(e)}")


    def copy_text(self, entry_widget):
        try:
            import pyperclip
            pyperclip.copy(entry_widget.get())
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(entry_widget.get())
            self.master.update()

    def copy_hash_text(self):
        try:
            import pyperclip
            text = self.sha1_output.get("0.0", "end")
            pyperclip.copy(text)
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(self.sha1_output.get("0.0", "end"))
            self.master.update()

    def show_message(self, msg):
        msg_label = ctk.CTkLabel(self, text=msg, font=("Helvetica", 12), text_color="#00d700" if "successfully" in msg else "#ff6b6b")
        msg_label.pack(pady=5)
        msg_label.after(2000, msg_label.destroy)

