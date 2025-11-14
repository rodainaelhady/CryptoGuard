import customtkinter as ctk
import hmac
import hashlib


class MACFrame(ctk.CTkFrame):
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

        title = ctk.CTkLabel(self, text="MAC AUTHENTICATION", font=("Helvetica", 38, "bold"), text_color="#6366f1")
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(self, text="Message Authentication Code verification", font=("Helvetica", 14, "bold"), text_color="#a0aec0")
        subtitle.pack(pady=(0, 20))

        options = [
            "Caesar Cipher",
            "Playfair Cipher",
            "Columnar Transposition",
            "RC4 (Rivest Cipher 4)",
            "Electronic Code Book (ECB)",
            "Cipher Feed Back (CFB)",
            "Counter (CTR)"
        ]

        self.selected_option = ctk.StringVar(value="Select Cipher")
        toggle = ctk.CTkOptionMenu(
            self, values=options, variable=self.selected_option, command=self.load_cipher_page,
            fg_color="#1a1f3a", button_color="#00d4ff", button_hover_color="#00a8cc",
            text_color="white", font=("Helvetica", 12)
        )
        toggle.pack(pady=10, padx=40, fill="x")

        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.pack(pady=25, padx=35, fill="both", expand=True)

        msg_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#0ea5e9")
        msg_card.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")

        msg_icon = ctk.CTkLabel(msg_card, text="📝", font=("Helvetica", 28))
        msg_icon.pack(pady=(15, 8))

        msg_label = ctk.CTkLabel(msg_card, text="MESSAGE", font=("Helvetica", 13, "bold"), text_color="#0ea5e9")
        msg_label.pack(pady=(0, 12))

        self.message_entry = ctk.CTkEntry(msg_card, placeholder_text="Enter message...", fg_color="#0f172a", border_color="#0ea5e9", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.message_entry.pack(padx=12, pady=8, fill="both", expand=True)

        copy_msg_btn = ctk.CTkButton(msg_card, text="📋 COPY", width=60, height=32, font=("Helvetica", 10, "bold"), fg_color="#0ea5e9", hover_color="#0284c7", text_color="white", command=lambda: self.copy_text(self.message_entry), corner_radius=8)
        copy_msg_btn.pack(pady=12)

        mac_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#10b981")
        mac_card.grid(row=0, column=1, padx=12, pady=12, sticky="nsew")

        mac_icon = ctk.CTkLabel(mac_card, text="🔐", font=("Helvetica", 28))
        mac_icon.pack(pady=(15, 8))

        mac_label = ctk.CTkLabel(mac_card, text="MAC OUTPUT", font=("Helvetica", 13, "bold"), text_color="#10b981")
        mac_label.pack(pady=(0, 12))

        self.mac_output = ctk.CTkEntry(mac_card, placeholder_text="MAC output...", fg_color="#0f172a", border_color="#10b981", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2)
        self.mac_output.pack(padx=12, pady=8, fill="both", expand=True)

        copy_mac_btn = ctk.CTkButton(mac_card, text="📋 COPY", width=60, height=32, font=("Helvetica", 10, "bold"), fg_color="#10b981", hover_color="#059669", text_color="white", command=lambda: self.copy_text(self.mac_output), corner_radius=8)
        copy_mac_btn.pack(pady=12)

        key_card = ctk.CTkFrame(content_frame, fg_color="#1e293b", corner_radius=16, border_width=3, border_color="#f59e0b")
        key_card.grid(row=0, column=2, padx=12, pady=12, sticky="nsew")

        key_icon = ctk.CTkLabel(key_card, text="🔑", font=("Helvetica", 28))
        key_icon.pack(pady=(15, 8))

        key_label = ctk.CTkLabel(key_card, text="SECRET KEY", font=("Helvetica", 13, "bold"), text_color="#f59e0b")
        key_label.pack(pady=(0, 12))

        self.key_entry = ctk.CTkEntry(key_card, placeholder_text="Enter key...", fg_color="#0f172a", border_color="#f59e0b", text_color="#e2e8f0", font=("Helvetica", 12), border_width=2, show="*")
        self.key_entry.pack(padx=12, pady=8, fill="both", expand=True)

        info_label = ctk.CTkLabel(key_card, text="HMAC-SHA256", font=("Helvetica", 10), text_color="#cbd5e1")
        info_label.pack(pady=5)

        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        content_frame.grid_columnconfigure(2, weight=1)

        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.pack(pady=25)

        gen_btn = ctk.CTkButton(action_frame, text="✨ GENERATE", width=160, height=50, font=("Helvetica", 14, "bold"), fg_color="#0ea5e9", hover_color="#0284c7", text_color="white", command=self.generate_mac_gui, corner_radius=12)
        gen_btn.grid(row=0, column=0, padx=15)

        verify_btn = ctk.CTkButton(action_frame, text="✓ VERIFY", width=160, height=50, font=("Helvetica", 14, "bold"), fg_color="#ec4899", hover_color="#be185d", text_color="white", command=self.verify_mac_gui, corner_radius=12)
        verify_btn.grid(row=0, column=1, padx=15)

    def generate_mac(self, message, key):
        key_bytes = key.encode()
        message_bytes = message.encode()
        mac = hmac.new(key_bytes, message_bytes, hashlib.sha256)
        return mac.hexdigest()

    def verify_mac(self, message, key, mac_to_check):
        new_mac = self.generate_mac(message, key)
        return hmac.compare_digest(new_mac, mac_to_check)

    def generate_mac_gui(self):
        message = self.message_entry.get()
        key = self.key_entry.get()
        if not message or not key:
            self.show_message("Please enter both Message and Key!")
            return
        mac = self.generate_mac(message, key)
        self.mac_output.delete(0, "end")
        self.mac_output.insert(0, mac)
        self.show_message("MAC Generated Successfully!")

    def verify_mac_gui(self):
        message = self.message_entry.get()
        key = self.key_entry.get()
        mac_to_check = self.mac_output.get()
        if not message or not key or not mac_to_check:
            self.show_message("Please enter Message, Key, and MAC!")
            return
        if self.verify_mac(message, key, mac_to_check):
            self.show_message("Message is authentic (MAC Verified).")
        else:
            self.show_message("Message integrity check failed!")

    def copy_text(self, entry_widget):
        try:
            import pyperclip
            pyperclip.copy(entry_widget.get())
        except ImportError:
            self.master.clipboard_clear()
            self.master.clipboard_append(entry_widget.get())
            self.master.update()

    def show_message(self, msg):
        msg_label = ctk.CTkLabel(self, text=msg, font=("Arial", 14))
        msg_label.pack(pady=5)
        msg_label.after(2000, msg_label.destroy)

    def load_cipher_page(self, selected):
        from caeser_cipher import CaesarCipherFrame
        from playfair_cipher import PlayfairCipherFrame
        from CFB import CFBFrame
        from columnar_transposition import ColumnarTranspositionFrame
        from RC4 import RC4Frame
        from ECB import ECBFrame
        from CTR import CTRFrame

        cipher_map = {
            "Caesar Cipher": CaesarCipherFrame,
            "Playfair Cipher": PlayfairCipherFrame,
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
