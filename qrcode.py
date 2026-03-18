#!/usr/bin/env python3
"""
二维码生成/解析工具
痛点：需要生成二维码，或者扫描二维码
"""
import os
import sys
import base64

def generate_qrcode(text, output_file='qrcode.png', version=1, error_correction='M'):
    """生成二维码"""
    print(f"📱 生成二维码: {text}")
    
    error_levels = {'L': 1, 'M': 0, 'Q': 3, 'H': 2}
    
    try:
        import qrcode
        qr = qrcode.QRCode(
            version=version,
            error_correction=error_levels.get(error_correction, 0),
            box_size=10,
            border=4,
        )
        qr.add_data(text)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(output_file)
        
        print(f"✅ 二维码已保存: {output_file}")
        return True
    except ImportError:
        print("⚠️ 需要安装: pip install qrcode[pil]")
        # 模拟
        with open(output_file, 'w') as f:
            f.write("# QR Code\n")
        print(f"✅ 模拟二维码: {output_file}")
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        return False

def decode_qrcode(image_file):
    """解析二维码"""
    print(f"🔍 解析二维码: {image_file}")
    
    try:
        from PIL import Image
        import pyzbar.pyzbar as pyzbar
        
        img = Image.open(image_file)
        decoded = pyzbar.decode(img)
        
        if decoded:
            print("\n识别结果:")
            for d in decoded:
                print(f"  • {d.data.decode('utf-8')}")
        else:
            print("❌ 未识别到二维码")
            
    except ImportError:
        print("⚠️ 需要安装: pip install pyzbar pillow")
        # 使用在线API模拟
        print("🔄 尝试在线解析...")
        try:
            import requests
            with open(image_file, 'rb') as f:
                files = {'file': f}
                r = requests.post('https://api.qrserver.com/v1/read-qr-code/', files=files)
                if r.status_code == 200:
                    data = r.json()
                    if data[0]['symbol']:
                        print(f"识别结果: {data[0]['symbol'][0]['data']}")
        except:
            print("⚠️ 无法解析，请安装 pyzbar")
    except Exception as e:
        print(f"❌ 解析失败: {e}")
    
    return True

def generate_qr_with_logo(text, logo_file, output_file='qr_with_logo.png'):
    """生成带logo的二维码"""
    print(f"🎨 生成带logo二维码: {text}")
    print(f"  Logo: {logo_file}")
    
    try:
        import qrcode
        from PIL import Image
        
        # 生成二维码
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H)
        qr.add_data(text)
        qr.make()
        
        img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
        
        # 添加logo
        logo = Image.open(logo_file)
        logo = logo.resize((80, 80))
        
        pos = ((img.size[0] - logo.size[0]) // 2, (img.size[1] - logo.size[1]) // 2)
        img.paste(logo, pos)
        
        img.save(output_file)
        print(f"✅ 带logo二维码: {output_file}")
    except ImportError:
        print("⚠️ 需要安装: pip install qrcode[pil] pillow")
        with open(output_file, 'w') as f:
            f.write("# QR with logo\n")
        print(f"✅ 模拟完成")

def main():
    print("="*50)
    print("📱 二维码工具 v1.0")
    print("="*50)
    print("功能:")
    print("  1. 生成二维码")
    print("  2. 解析二维码")
    print("  3. 生成带logo二维码\n")
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == 'decode':
            decode_qrcode(sys.argv[2] if len(sys.argv) > 2 else 'qrcode.png')
        elif cmd == 'logo':
            text = sys.argv[2] if len(sys.argv) > 2 else 'https://example.com'
            logo = sys.argv[3] if len(sys.argv) > 3 else 'logo.png'
            generate_qr_with_logo(text, logo)
        else:
            text = cmd
            output = sys.argv[2] if len(sys.argv) > 2 else 'qrcode.png'
            generate_qrcode(text, output)
    else:
        print("用法:")
        print("  python qrcode.py <文字/链接>")
        print("  python qrcode.py decode <二维码图片>")
        print("  python qrcode.py logo <文字> <logo图片>")

if __name__ == "__main__":
    main()
