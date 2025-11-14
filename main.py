import customtkinter as ctk
from single_key import single_keyFrame
from two_keys import two_keysFrame
from keyless import keylessFrame

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🔐 CryptoGuard")
        self.geometry("1200x800")
        self.resizable(True, True)
        self.minsize(1000, 700)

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

        self.current_frame = None
        self.show_main_menu()

    def adjust_color_brightness(self, hex_color, factor):
        """Adjust color brightness"""
        hex_color = hex_color.lstrip('#')
        r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
        r, g, b = min(255, int(r * factor)), min(255, int(g * factor)), min(255, int(b * factor))
        return f'#{r:02x}{g:02x}{b:02x}'

    def clear_frame(self):
        if self.current_frame is not None:
            self.current_frame.destroy()
            self.current_frame = None

    def show_main_menu(self):
        self.clear_frame()

        self.current_frame = ctk.CTkFrame(self, fg_color=self.colors['bg'])
        self.current_frame.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(self.current_frame, fg_color=self.colors['bg'],
                                    corner_radius=0, height=120)
        header_frame.pack(fill="x", pady=30)
        header_frame.pack_propagate(False)

        title = ctk.CTkLabel(header_frame, text="🔐 CryptoGuard",
                            font=ctk.CTkFont(size=48, weight="bold"),
                            text_color=self.colors['accent'])
        title.pack(pady=20)

        subtitle = ctk.CTkLabel(header_frame,
                               text="Select the encryption type:",
                               font=ctk.CTkFont(size=16),
                               text_color=self.colors['text_dim'])
        subtitle.pack()

        cards_container = ctk.CTkFrame(self.current_frame, fg_color="transparent")
        cards_container.pack(expand=True, pady=50)

        cards_data = [
            {
                'icon': '🔓',
                'title': 'Keyless',
                'subtitle': 'SHA-1 Hashing',
                'desc': 'One-way cryptographic\nhash function',
                'color': '#3b82f6',
                'command': self.show_keyless_page
            },
            {
                'icon': '🔑',
                'title': 'Single Key',
                'subtitle': '8 Algorithms',
                'desc': 'Caesar, Playfair, RC4\nand more ciphers',
                'color': '#8b5cf6',
                'command': self.show_single_key_page
            },
            {
                'icon': '🔐',
                'title': 'Two Keys',
                'subtitle': 'RSA Encryption',
                'desc': 'Public-key cryptography\nwith key generation',
                'color': '#ec4899',
                'command': self.show_two_keys_page
            }
        ]

        for i, card in enumerate(cards_data):
            card_frame = ctk.CTkFrame(cards_container, fg_color=self.colors['card'],
                                     corner_radius=20, width=320, height=340)
            card_frame.grid(row=0, column=i, padx=20, pady=10)
            card_frame.pack_propagate(False)

            icon_label = ctk.CTkLabel(card_frame, text=card['icon'],
                                     font=ctk.CTkFont(size=64))
            icon_label.pack(pady=(20, 5))

            title_label = ctk.CTkLabel(card_frame, text=card['title'],
                                      font=ctk.CTkFont(size=26, weight="bold"),
                                      text_color=card['color'])
            title_label.pack(pady=5)

            subtitle_label = ctk.CTkLabel(card_frame, text=card['subtitle'],
                                         font=ctk.CTkFont(size=14),
                                         text_color=self.colors['text_dim'])
            subtitle_label.pack(pady=2)

            desc_label = ctk.CTkLabel(card_frame, text=card['desc'],
                                     font=ctk.CTkFont(size=12),
                                     text_color=self.colors['text_dim'],
                                     justify="center")
            desc_label.pack(pady=8)

            btn = ctk.CTkButton(card_frame, text="Launch →",
                               command=card['command'],
                               fg_color=card['color'],
                               hover_color=self.adjust_color_brightness(card['color'], 1.2),
                               corner_radius=15,
                               height=48,
                               font=ctk.CTkFont(size=16, weight="bold"))
            btn.pack(pady=15, padx=60, fill="x")


    def show_single_key_page(self):
        self.clear_frame()
        self.current_frame = single_keyFrame(self, self.show_main_menu)
        self.current_frame.pack(expand=True, fill="both")

    def show_two_keys_page(self):
        self.clear_frame()
        self.current_frame = two_keysFrame(self, self.show_main_menu)
        self.current_frame.pack(expand=True, fill="both")

    def show_keyless_page(self):
        self.clear_frame()
        self.current_frame = keylessFrame(self, self.show_main_menu)
        self.current_frame.pack(expand=True, fill="both")

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()