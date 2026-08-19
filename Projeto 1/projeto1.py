import PyPDF2
import os 

merger = PyPDF2.PdfMerger()

print("Diretório atual:", os.getcwd())

# Caminho absoluto para evitar erros
caminho = r"C:\Users\Joao\Documentos\certificados"
lista_certificados = os.listdir(caminho)
lista_certificados.sort()
print(lista_certificados)

for certificados in lista_certificados:
    if certificados.endswith(".pdf"):
        merger.append(os.path.join(caminho, certificados))

merger.write("certificados_final.pdf")
merger.close()

