import customtkinter as ctk
from Cryptodome.PublicKey import RSA
from Cryptodome.Cipher import PKCS1_OAEP

class two_keysFrame(ctk.CTkFrame):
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
        
        self.public_key = None
        self.private_key = None
        
        self.create_main_content()

    def create_main_content(self):
        for widget in self.winfo_children():
            widget.destroy()

        header_frame = ctk.CTkFrame(self, fg_color=self.colors['bg'], height=60)
        header_frame.pack(fill="x", padx=20, pady=(15, 0))

        back_btn = ctk.CTkButton(
            header_frame, 
            text="← BACK", 
            width=100, 
            height=35,
            font=("Helvetica", 11, "bold"),
            fg_color="#1a1f3a",
            hover_color="#0a0e27",
            text_color="white",
            command=self.back_callback,
            corner_radius=8
        )
        back_btn.pack(side="left", padx=0)

        title = ctk.CTkLabel(
            self, 
            text="TWO KEYS ENCRYPTION (RSA)", 
            font=("Helvetica", 38, "bold"),
            text_color="#6366f1"
        )
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Public & Private Key Encryption",
            font=("Helvetica", 14, "bold"),
            text_color="#a0aec0"
        )
        subtitle.pack(pady=(0, 20))

        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.pack(pady=25, padx=35, fill="both", expand=True)

        key_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#ec4899")
        key_card.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")

        key_icon = ctk.CTkLabel(key_card, text="🔑", font=("Helvetica", 28))
        key_icon.pack(pady=(15, 8))

        key_label = ctk.CTkLabel(
            key_card, 
            text="KEY GENERATION", 
            font=("Helvetica", 13, "bold"),
            text_color="#ec4899"
        )
        key_label.pack(pady=(0, 12))

        gen_btn = ctk.CTkButton(
            key_card, 
            text="🔧 GENERATE", 
            width=150, 
            height=45,
            font=("Helvetica", 12, "bold"),
            fg_color="#ec4899",
            hover_color="#be185d",
            text_color="white",
            command=self.generate_keys,
            corner_radius=10
        )
        gen_btn.pack(pady=12)

        self.key_status = ctk.CTkLabel(
            key_card,
            text="❌ No keys generated",
            font=("Helvetica", 11, "bold"),
            text_color="#fca5a5"
        )
        self.key_status.pack(pady=8)

        # Card 2: Plain Text (Blue)
        plain_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#0ea5e9")
        plain_card.grid(row=0, column=1, padx=12, pady=12, sticky="nsew")

        plain_icon = ctk.CTkLabel(plain_card, text="📝", font=("Helvetica", 28))
        plain_icon.pack(pady=(15, 8))

        plain_label = ctk.CTkLabel(
            plain_card, 
            text="PLAIN TEXT", 
            font=("Helvetica", 13, "bold"),
            text_color="#0ea5e9"
        )
        plain_label.pack(pady=(0, 12))

        self.plain_text = ctk.CTkEntry(
            plain_card, 
            placeholder_text="Enter text...",
            fg_color="#0f172a",
            border_color="#0ea5e9",
            text_color="#e2e8f0",
            font=("Helvetica", 12),
            border_width=2
        )
        self.plain_text.pack(padx=12, pady=8, fill="both", expand=True)

        copy_plain_btn = ctk.CTkButton(
            plain_card, 
            text="📋 COPY", 
            width=60, 
            height=32,
            font=("Helvetica", 10, "bold"),
            fg_color="#0ea5e9",
            hover_color="#0284c7",
            text_color="white",
            command=lambda: self.copy_text(self.plain_text),
            corner_radius=8
        )
        copy_plain_btn.pack(pady=12)

        # Card 3: Cipher Text (Green)
        cipher_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#10b981")
        cipher_card.grid(row=0, column=2, padx=12, pady=12, sticky="nsew")

        cipher_icon = ctk.CTkLabel(cipher_card, text="🔐", font=("Helvetica", 28))
        cipher_icon.pack(pady=(15, 8))

        cipher_label = ctk.CTkLabel(
            cipher_card, 
            text="CIPHER TEXT", 
            font=("Helvetica", 13, "bold"),
            text_color="#10b981"
        )
        cipher_label.pack(pady=(0, 12))

        self.cipher_text = ctk.CTkTextbox(
            cipher_card, 
            fg_color="#0f172a",
            border_color="#10b981",
            text_color="#e2e8f0",
            font=("Helvetica", 10),
            border_width=2
        )
        self.cipher_text.pack(padx=12, pady=8, fill="both", expand=True)

        copy_cipher_btn = ctk.CTkButton(
            cipher_card, 
            text="📋 COPY", 
            width=60, 
            height=32,
            font=("Helvetica", 10, "bold"),
            fg_color="#10b981",
            hover_color="#059669",
            text_color="white",
            command=lambda: self.copy_cipher_text(),
            corner_radius=8
        )
        copy_cipher_btn.pack(pady=12)

        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        content_frame.grid_columnconfigure(2, weight=1)

        # Action buttons
        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.pack(pady=25)

        encrypt_btn = ctk.CTkButton(
            action_frame, 
            text="🔒 ENCRYPT", 
            width=160, 
            height=50,
            font=("Helvetica", 14, "bold"),
            fg_color="#0ea5e9",
            hover_color="#0284c7",
            text_color="white",
            command=self.encrypt_text,
            corner_radius=12
        )
        encrypt_btn.grid(row=0, column=0, padx=15)

        decrypt_btn = ctk.CTkButton(
            action_frame, 
            text="🔓 DECRYPT", 
            width=150, 
            height=45,
            font=("Helvetica", 13, "bold"),
            fg_color="#ff006e",
            hover_color="#c1003c",
            text_color="white",
            command=self.decrypt_text,
            corner_radius=10
        )
        decrypt_btn.grid(row=0, column=1, padx=15)

    def generate_keys(self):
        try:
            key = RSA.generate(2048)
            self.public_key = key.publickey()
            self.private_key = key
            self.key_status.configure(text="✅ Keys generated successfully!", text_color="#00d700")
            self.show_message("✅ Keys generated successfully!")
        except Exception as e:
            self.key_status.configure(text=f"❌ Error: {str(e)}", text_color="#ff6b6b")

    def encrypt_text(self):
        try:
            if not self.public_key:
                self.show_message("❌ Generate keys first!")
                return
            
            plaintext = self.plain_text.get()
            if not plaintext:
                self.show_message("❌ Enter text to encrypt!")
                return

            cipher = PKCS1_OAEP.new(self.public_key)
            ciphertext = cipher.encrypt(plaintext.encode())
            
            self.cipher_text.configure(state="normal")
            self.cipher_text.delete("0.0", "end")
            self.cipher_text.insert("0.0", ciphertext.hex())
            self.cipher_text.configure(state="disabled")
            self.show_message("✅ Encryption successful!")
        except Exception as e:
            self.show_message(f"❌ Encryption error: {str(e)}")

    def decrypt_text(self):
        try:
            if not self.private_key:
                self.show_message("❌ Generate keys first!")
                return
            
            ciphertext_hex = self.cipher_text.get("0.0", "end").strip()
            if not ciphertext_hex:
                self.show_message("❌ No cipher text!")
                return

            ciphertext = bytes.fromhex(ciphertext_hex)
            cipher = PKCS1_OAEP.new(self.private_key)
            plaintext = cipher.decrypt(ciphertext)
            
            self.plain_text.delete(0, "end")
            self.plain_text.insert(0, plaintext.decode())
            self.show_message("✅ Decryption successful!")
        except Exception as e:
            self.show_message(f"❌ Decryption error: {str(e)}")

    def copy_text(self, entry_widget):
        try:
            import pyperclip
            pyperclip.copy(entry_widget.get())
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(entry_widget.get())
            self.master.update()

    def copy_cipher_text(self):
        try:
            import pyperclip
            text = self.cipher_text.get("0.0", "end")
            pyperclip.copy(text)
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(self.cipher_text.get("0.0", "end"))
            self.master.update()

    def show_message(self, msg):
        msg_label = ctk.CTkLabel(self, text=msg, font=("Helvetica", 12), text_color="#00d700" if "✅" in msg else "#ff6b6b")
        msg_label.pack(pady=5)
        msg_label.after(2000, msg_label.destroy)

