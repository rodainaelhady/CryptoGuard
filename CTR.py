import customtkinter as ctk
import base64
from Cryptodome.Cipher import AES
from Cryptodome.Util import Counter


class CTRFrame(ctk.CTkFrame):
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

    def encrypt_ctr(self, plain_text, key):
        key_bytes = key.encode('utf-8')
        if len(key_bytes) not in (16, 24, 32):
            raise ValueError("Key must be 16, 24 or 32 bytes long")

        ctr = Counter.new(128, initial_value=1234567890123456)
        cipher = AES.new(key_bytes, AES.MODE_CTR, counter=ctr)
        cipher_bytes = cipher.encrypt(plain_text.encode('utf-8'))
        return base64.b64encode(cipher_bytes).decode('utf-8')

    def decrypt_ctr(self, cipher_text, key):
        key_bytes = key.encode('utf-8')
        if len(key_bytes) not in (16, 24, 32):
            raise ValueError("Key must be 16, 24 or 32 bytes long")

        ctr = Counter.new(128, initial_value=1234567890123456)
        cipher = AES.new(key_bytes, AES.MODE_CTR, counter=ctr)
        cipher_bytes = base64.b64decode(cipher_text)
        plain_bytes = cipher.decrypt(cipher_bytes)
        return plain_bytes.decode('utf-8')

    def create_main_content(self):
        for widget in self.winfo_children():
            widget.destroy()

        header_frame = ctk.CTkFrame(self, fg_color="#0a0e27")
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

        title = ctk.CTkLabel(self, text="CTR MODE ENCRYPTION", font=("Helvetica", 38, "bold"), text_color="#6366f1")
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(self, text="Counter mode stream cipher", font=("Helvetica", 14, "bold"), text_color="#a0aec0")
        subtitle.pack(pady=(0, 20))

        options = [
            "Caesar Cipher",
            "Playfair Cipher",
            "Columnar Transposition",
            "RC4 (Rivest Cipher 4)",
            "Message authentication code (MAC)",
            "Electronic Code Book (ECB)",
            "Cipher Feed Back (CFB)"
        ]

        self.selected_option = ctk.StringVar(value="Select Cipher")
        toggle = ctk.CTkOptionMenu(
            self, values=options, variable=self.selected_option, command=self.load_cipher_page,
            fg_color="#1f2937", button_color="#00d4ff", button_hover_color="#00a8cc",
            text_color="white", font=("Helvetica", 11)
        )
        toggle.pack(pady=10, padx=20, fill="x")

        text_frame = ctk.CTkFrame(self, fg_color="transparent")
        text_frame.pack(pady=25, padx=35, fill="both", expand=True)

        plain_card = ctk.CTkFrame(text_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#0ea5e9")
        plain_card.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")

        plain_icon = ctk.CTkLabel(plain_card, text="📝", font=("Helvetica", 28))
        plain_icon.pack(pady=(15, 8))

        plain_label = ctk.CTkLabel(plain_card, text="PLAIN TEXT", font=("Helvetica", 13, "bold"), text_color="#0ea5e9")
        plain_label.pack(pady=(0, 12))

        self.plain_text = ctk.CTkEntry(plain_card, placeholder_text="Enter text...", fg_color="#0f172a", border_color="#0ea5e9", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.plain_text.pack(padx=12, pady=8, fill="both", expand=True)

        copy_plain_btn = ctk.CTkButton(plain_card, text="📋 COPY", width=60, height=32, font=("Helvetica", 10, "bold"), fg_color="#0ea5e9", hover_color="#0284c7", text_color="white", command=lambda: self.copy_text(self.plain_text), corner_radius=8)
        copy_plain_btn.pack(pady=12)

        cipher_card = ctk.CTkFrame(text_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#10b981")
        cipher_card.grid(row=0, column=1, padx=12, pady=12, sticky="nsew")

        cipher_icon = ctk.CTkLabel(cipher_card, text="🔐", font=("Helvetica", 28))
        cipher_icon.pack(pady=(15, 8))

        cipher_label = ctk.CTkLabel(cipher_card, text="CIPHER TEXT", font=("Helvetica", 13, "bold"), text_color="#10b981")
        cipher_label.pack(pady=(0, 12))

        self.cipher_text = ctk.CTkEntry(cipher_card, placeholder_text="Encrypted text...", fg_color="#0f172a", border_color="#10b981", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.cipher_text.pack(padx=12, pady=8, fill="both", expand=True)

        copy_cipher_btn = ctk.CTkButton(cipher_card, text="📋 COPY", width=60, height=32, font=("Helvetica", 10, "bold"), fg_color="#10b981", hover_color="#059669", text_color="white", command=lambda: self.copy_text(self.cipher_text), corner_radius=8)
        copy_cipher_btn.pack(pady=12)

        key_card = ctk.CTkFrame(text_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#f59e0b")
        key_card.grid(row=0, column=2, padx=12, pady=12, sticky="nsew")

        key_icon = ctk.CTkLabel(key_card, text="🔑", font=("Helvetica", 28))
        key_icon.pack(pady=(15, 8))

        key_label = ctk.CTkLabel(key_card, text="AES KEY", font=("Helvetica", 13, "bold"), text_color="#f59e0b")
        key_label.pack(pady=(0, 12))

        self.key_entry = ctk.CTkEntry(key_card, placeholder_text="Enter key...", fg_color="#0f172a", border_color="#f59e0b", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.key_entry.pack(padx=12, pady=8, fill="both", expand=True)

        info_label = ctk.CTkLabel(key_card, text="16/24/32 chars", font=("Helvetica", 10), text_color="#cbd5e1")
        info_label.pack(pady=5)

        text_frame.grid_columnconfigure(0, weight=1)
        text_frame.grid_columnconfigure(1, weight=1)
        text_frame.grid_columnconfigure(2, weight=1)

        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.pack(pady=25)

        encrypt_btn = ctk.CTkButton(action_frame, text="🔒 ENCRYPT", width=160, height=50, font=("Helvetica", 14, "bold"), fg_color="#0ea5e9", hover_color="#0284c7", text_color="white", command=self.encrypt_text, corner_radius=12)
        encrypt_btn.grid(row=0, column=0, padx=15)

        decrypt_btn = ctk.CTkButton(action_frame, text="🔓 DECRYPT", width=160, height=50, font=("Helvetica", 14, "bold"), fg_color="#ec4899", hover_color="#be185d", text_color="white", command=self.decrypt_text, corner_radius=12)
        decrypt_btn.grid(row=0, column=1, padx=15)

    def encrypt_text(self):
        text = self.plain_text.get()
        key = self.key_entry.get()
        if not text or not key:
            self.show_message("Please enter both text and key.")
            return

        try:
            encrypted = self.encrypt_ctr(text, key)
            self.cipher_text.delete(0, "end")
            self.cipher_text.insert(0, encrypted)
        except Exception as e:
            self.show_message(f"Encryption failed: {str(e)}")

    def decrypt_text(self):
        text = self.cipher_text.get()
        key = self.key_entry.get()
        if not text or not key:
            self.show_message("Please enter both text and key.")
            return

        try:
            decrypted = self.decrypt_ctr(text, key)
            self.plain_text.delete(0, "end")
            self.plain_text.insert(0, decrypted)
        except Exception as e:
            self.show_message("Decryption failed! Maybe wrong key or invalid data.")

    def show_message(self, msg):
        msg_box = ctk.CTkLabel(self, text=msg, text_color="red")
        msg_box.pack()
        self.after(3000, msg_box.destroy)

    def copy_text(self, entry_widget):
        try:
            import pyperclip
            pyperclip.copy(entry_widget.get())
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(entry_widget.get())
            self.master.update()

    def load_cipher_page(self, selected):
        from caeser_cipher import CaesarCipherFrame
        from playfair_cipher import PlayfairCipherFrame
        from MAC import MACFrame
        from CFB import CFBFrame
        from columnar_transposition import ColumnarTranspositionFrame
        from RC4 import RC4Frame
        from ECB import ECBFrame

        cipher_map = {
            "Caesar Cipher": CaesarCipherFrame,
            "Playfair Cipher": PlayfairCipherFrame,
            "Message authentication code (MAC)": MACFrame,
            "Cipher Feed Back (CFB)": CFBFrame,
            "Columnar Transposition": ColumnarTranspositionFrame,
            "RC4 (Rivest Cipher 4)": RC4Frame,
            "Electronic Code Book (ECB)": ECBFrame,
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
