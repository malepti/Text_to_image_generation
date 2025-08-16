# Text-to-Image Generation (Streamlit + Stable Diffusion XL + GFPGAN)

This project is a full **text-to-image generation web app** using **Stable Diffusion (RealVisXL V4.0)** with optional **face restoration using GFPGAN**, deployed via **Streamlit** and compatible with **Google Colab**.

It allows the user to input any descriptive prompt and generate a high-quality photorealistic image — especially optimized for realistic **human faces** such as portraits in Indian saree attire.

---

## 🚀 Features

- ✅ Text prompt → Photorealistic image generation
- ✅ Uses RealVisXL finetune (Stable Diffusion XL) for better faces and anatomy
- ✅ Optional face enhancement using GFPGAN
- ✅ Runs in Google Colab GPU
- ✅ Streamlit interface with single-click generation
- 🧾 Can be modified and deployed easily

---

## 📂 Technologies Used

| Stack                 | Purpose                            |
|----------------------|-------------------------------------|
| Python 3.x            | Programming language                |
| PyTorch >= 2.1.2      | Model backend (CUDA)                |
| Diffusers             | Stable Diffusion Pipeline           |
| GFPGAN                | Face restoration                    |
| Streamlit             | Web UI for prompt input             |
| Google Colab          | GPU runtime (Tesla T4)              |

---

## ⚙️ How to Run (Google Colab)

1. Open the Colab notebook `Text_to_image_working_code_.ipynb`
2. Run the environment installation cell
3. Manually test the pipeline in a code cell
4. Run the Streamlit launcher cell
5. A public URL will be printed (via Colab’s proxy) to open the app

---

## 📝 Example Prompt

Use prompts like:

"""ultra realistic portrait of a young Indian man, natural lighting, detailed skin texture, soft focus, 4k"""