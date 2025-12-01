# importaçãop de bibliotecas
from gtts import gTTS #Biblioteca para conversão de texto em fala
import sys # Biblioteca para manipulação de argumentos de linha de comando

#setup do programa

# 1-Definiçãop do nome do arquivo de saida
NOME_ARQUIVO_MP3 = "saida_audio_digitado.mp3" # nome do arquivo de saida

# 2- Definição do idioma
IDIOMA_VOZ = "pt" # código de idioma (portugues)

#Função principal 

def converter_texto_digitado_para_audio():

    #Apresentaçã do programa
    print ("-" * 50)
    print ("Conversor de texto para audio")
    print ("-" * 50)

    #Entrada de dados
    print ("Digite o texto que deseja converter em audio")
    print ("(Precione ENTER para finalizar a digitação)")

    #salvamento do texto digitado
    conteudo_texto = input("\n Digite o texto ")

    #validação do conteudo digitado

    if not conteudo_texto.strip():
        print("ERRO: nenhum texto foi digitado. encerramento do programa")
        sys.exit()

    #convertendo texto em audio
    print("\n convertendo texto em audio...")

    try:
        #criamento do objeto gTTS com texto e indioma especificados
        tts = gTTS(text=conteudo_texto, lang= IDIOMA_VOZ, slow=False)

        #salvando o artquivo de audip
        tts.save(NOME_ARQUIVO_MP3)

        #Conlcusao do programazudo
        print ("-" * 50)
        print("\n Conversão finbalizada acom exito!!!")
        print(f"Arquivo de audio gerado com sucesso: '{NOME_ARQUIVO_MP3}'")
        print(f"O idioma do audio é:'{IDIOMA_VOZ}'")
        print("Obrigado por utilizar o conversor de texto para audio!!!")
        print ("-" * 50)
    except Exception as e:
        print(f"ERRO: ocorreu um errozudo no conversor de audio. detalhes: {e}")
        sys.exit()

#execução do programa
if __name__ == "__main__":
    converter_texto_digitado_para_audio()