import customtkinter as ctk


class CaesarCipherFrame(ctk.CTkFrame):
    def __init__(self, master, back_callback):
        super().__init__(master)
        self.master = master
        self.back_callback = back_callback
        self.current_child = None
        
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

        header_frame = ctk.CTkFrame(self, fg_color=self.colors['bg'])
        header_frame.pack(fill="x", padx=25, pady=(20, 0))

        back_btn = ctk.CTkButton(
            header_frame, 
            text="← BACK", 
            width=120, 
            height=40,
            font=("Helvetica", 12, "bold"),
            fg_color="#1a1f3a",
            hover_color="#0a0e27",
            text_color="white",
            command=self.back_callback,
            corner_radius=10
        )
        back_btn.pack(side="left")

        title = ctk.CTkLabel(self, text="CAESAR CIPHER", font=("Helvetica", 38, "bold"), text_color="#6366f1")
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(self, text="Shift cipher encryption", font=("Helvetica", 14, "bold"), text_color="#a0aec0")
        subtitle.pack(pady=(0, 20))

        options = [
            "Playfair Cipher",
            "Columnar Transposition",
            "RC4 (Rivest Cipher 4)",
            "Message authentication code (MAC)",
            "Electronic Code Book (ECB)",
            "Cipher Feed Back (CFB)",
            "Counter (CTR)"
        ]

        self.selected_option = ctk.StringVar(value="Select Cipher")
        toggle = ctk.CTkOptionMenu(
            self, values=options, variable=self.selected_option, command=self.load_cipher_page,
            fg_color="#1a1f3a", button_color="#0ea5e9", button_hover_color="#0284c7",
            text_color="white", font=("Helvetica", 13, "bold")
        )
        toggle.pack(pady=15, padx=50, fill="x")

        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.pack(pady=25, padx=35, fill="both", expand=True)

        plain_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#0ea5e9")
        plain_card.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")

        plain_icon = ctk.CTkLabel(plain_card, text="📝", font=("Helvetica", 28))
        plain_icon.pack(pady=(15, 8))

        plain_label = ctk.CTkLabel(plain_card, text="PLAIN TEXT", font=("Helvetica", 13, "bold"), text_color="#0ea5e9")
        plain_label.pack(pady=(0, 12))

        self.plain_text = ctk.CTkEntry(plain_card, placeholder_text="Enter text...", fg_color="#0f172a", border_color="#0ea5e9", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.plain_text.pack(padx=12, pady=8, fill="both", expand=True)

        copy_plain_btn = ctk.CTkButton(plain_card, text="📋 COPY", width=60, height=32, font=("Helvetica", 10, "bold"), fg_color="#0ea5e9", hover_color="#0284c7", text_color="white", command=lambda: self.copy_text(self.plain_text), corner_radius=8)
        copy_plain_btn.pack(pady=12)

        cipher_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#10b981")
        cipher_card.grid(row=0, column=1, padx=12, pady=12, sticky="nsew")

        cipher_icon = ctk.CTkLabel(cipher_card, text="🔐", font=("Helvetica", 28))
        cipher_icon.pack(pady=(15, 8))

        cipher_label = ctk.CTkLabel(cipher_card, text="CIPHER TEXT", font=("Helvetica", 13, "bold"), text_color="#10b981")
        cipher_label.pack(pady=(0, 12))

        self.cipher_text = ctk.CTkEntry(cipher_card, placeholder_text="Encrypted text...", fg_color="#0f172a", border_color="#10b981", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.cipher_text.pack(padx=12, pady=8, fill="both", expand=True)

        copy_cipher_btn = ctk.CTkButton(cipher_card, text="📋 COPY", width=60, height=32, font=("Helvetica", 10, "bold"), fg_color="#10b981", hover_color="#059669", text_color="white", command=lambda: self.copy_text(self.cipher_text), corner_radius=8)
        copy_cipher_btn.pack(pady=12)

        shift_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#6366f1")
        shift_card.grid(row=0, column=2, padx=12, pady=12, sticky="nsew")

        shift_icon = ctk.CTkLabel(shift_card, text="🔢", font=("Helvetica", 28))
        shift_icon.pack(pady=(15, 8))

        shift_label = ctk.CTkLabel(shift_card, text="SHIFT VALUE", font=("Helvetica", 13, "bold"), text_color="#6366f1")
        shift_label.pack(pady=(0, 12))

        self.shift_entry = ctk.CTkEntry(shift_card, placeholder_text="1-25", fg_color="#0f172a", border_color="#6366f1", text_color="#e2e8f0", font=("Helvetica", 12, "bold"), border_width=2)
        self.shift_entry.pack(padx=12, pady=8, fill="x")
        self.shift_entry.insert(0, "3")

        info_label = ctk.CTkLabel(shift_card, text="Default: 3", font=("Helvetica", 10, "bold"), text_color="#6366f1")
        info_label.pack(pady=8)

        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        content_frame.grid_columnconfigure(2, weight=1)

        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.pack(pady=25)

        encrypt_btn = ctk.CTkButton(action_frame, text="🔒 ENCRYPT", width=160, height=50, font=("Helvetica", 14, "bold"), fg_color="#0ea5e9", hover_color="#0284c7", text_color="white", command=self.encrypt_text, corner_radius=12)
        encrypt_btn.grid(row=0, column=0, padx=15)

        decrypt_btn = ctk.CTkButton(action_frame, text="🔓 DECRYPT", width=160, height=50, font=("Helvetica", 14, "bold"), fg_color="#ec4899", hover_color="#be185d", text_color="white", command=self.decrypt_text, corner_radius=12)
        decrypt_btn.grid(row=0, column=1, padx=15)

    def encrypt_text(self):
        try:
            text = self.plain_text.get()
            if not text:
                return
            
            shift = int(self.shift_entry.get())
            if shift < 1 or shift > 25:
                shift = 3
            
            result = ""
            for char in text:
                if char.isalpha():
                    if char.isupper():
                        result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                    else:
                        result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
                else:
                    result += char
            
            self.cipher_text.delete(0, "end")
            self.cipher_text.insert(0, result)
        except ValueError:
            self.shift_entry.delete(0, "end")
            self.shift_entry.insert(0, "3")

    def decrypt_text(self):
        try:
            text = self.cipher_text.get()
            if not text:
                return
            
            shift = int(self.shift_entry.get())
            if shift < 1 or shift > 25:
                shift = 3
            
            result = ""
            for char in text:
                if char.isalpha():
                    if char.isupper():
                        result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
                    else:
                        result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
                else:
                    result += char
            
            self.plain_text.delete(0, "end")
            self.plain_text.insert(0, result)
        except ValueError:
            self.shift_entry.delete(0, "end")
            self.shift_entry.insert(0, "3")

    def copy_text(self, entry_widget):
        try:
            import pyperclip
            pyperclip.copy(entry_widget.get())
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(entry_widget.get())
            self.master.update()

    def load_cipher_page(self, selected):
        from playfair_cipher import PlayfairCipherFrame
        from MAC import MACFrame
        from CFB import CFBFrame
        from columnar_transposition import ColumnarTranspositionFrame
        from RC4 import RC4Frame
        from ECB import ECBFrame
        from CTR import CTRFrame

        cipher_map = {
            "Playfair Cipher": PlayfairCipherFrame,
            "Message authentication code (MAC)": MACFrame,
            "Cipher Feed Back (CFB)": CFBFrame,
            "Columnar Transposition": ColumnarTranspositionFrame,
            "RC4 (Rivest Cipher 4)": RC4Frame,
            "Electronic Code Book (ECB)": ECBFrame,
            "Counter (CTR)": CTRFrame,
        }

        frame_class = cipher_map.get(selected)
        if frame_class:
            if self.current_child is not None:
                self.current_child.destroy()

            self.current_child = frame_class(self, self.back_callback)
            self.current_child.pack(fill="both", expand=True)
            for widget in self.winfo_children():
                if widget != self.current_child:
                    widget.pack_forget()

    def go_back(self):
        if self.current_child is not None:
            self.current_child.destroy()
            self.current_child = None
        self.create_main_content()
