Monitor de Hardware para Telas IPS USB (3.5 inch)

Motivação e Contexto:
	Este projeto nasceu da necessidade de monitoramento físico para servidores Linux (Ubuntu) utilizando
	displays IPS USB de 3.5 polegadas (comumente conhecidos como Turing Smart Screens).

	Originalmente, o fabricante fornece suporte apenas para Windows, através de um software proprietário
	de interface gráfica fechada. Como não existia uma solução nativa para sistemas baseados em Linux via
	terminal (CLI), este projeto foi desenvolvido do zero para preencher essa lacuna, permitindo
	que usuários de servidores e homelabs tenham acesso aos dados de hardware sem depender de um
	ambiente de desktop ou drivers proprietários.

Aspectos Técnicos:
	Diferente de monitores HDMI comuns, este display não é reconhecido como uma saída de vídeo padrão
	pelo sistema operacional (SO). O projeto utiliza os seguintes conceitos de Ciência da Computação:

	Comunicação Serial (UART):
		O script comunica-se diretamente com o chip QinHeng (ID 1a86:5722) via porta /dev/ttyACM0
		a uma taxa de 115200 baud.

	Manipulação de Buffer de Imagem:
		Como o hardware não aceita comandos de texto puro, a biblioteca Pillow (PIL) é usada para
		renderizar um canvas virtual de 320x480 pixels.

	Conversão de Espaço de Cor (RGB565):
		Para otimizar a transferência de dados via USB e respeitar a limitação do processador
		interno da tela, os pixels são convertidos manualmente de RGB888 (24 bits) para RGB565
		(16 bits) através de operações de bit-shifting.

	Protocolo de Escrita:
		A atualização da tela exige o envio de um cabeçalho hexadecimal específico (0xef 0xef 0x12),
		seguido pelo stream de bytes da imagem processada.

Requisitos de Hardware:
	Processador Intel Core i7
	Gabinete Thermaltake Commander MS-I Epic Edition
	Display IPS USB 3.5 polegadas (Turing Smart Screen)

Dependências do Sistema:
	Para o funcionamento correto, é necessário instalar as seguintes bibliotecas:
		python3-pil (Manipulação de imagem)
		python3-psutil (Leitura de hardware)
		python3-serial (Comunicação USB)
		lm-sensors (Leitura de temperatura)

	Comando de instalação: sudo apt install python3-pil python3-psutil python3-serial lm-sensors -y

Estrutura do Projeto:
	Localização: /home/carlos/monitor-lcd/
	tela_ips.py: Script principal em Python.
	README.md: Documentação do projeto.

Configuração da Automação (Systemd):
	O projeto foi configurado como um serviço do sistema para iniciar automaticamente com o servidor.

	Local do serviço: /etc/systemd/system/monitor-tela.service
	Conteúdo básico do serviço: [Unit] Description=Monitor de Hardware IPS After=network.target
	[Service] ExecStart=/usr/bin/python3 /home/carlos/monitor-lcd/tela_ips.py
	WorkingDirectory=/home/carlos/monitor-lcd Restart=always User=carlos
	[Install] WantedBy=multi-user.target

Comandos de Gerenciamento:
	Aplicar mudanças no serviço: sudo systemctl daemon-reload
	Reiniciar o monitor: sudo systemctl restart monitor-tela.service
	Verificar logs do sistema: sudo systemctl status monitor-tela.service

Engenharia Reversa e Protocolo:
	O display utiliza comunicação serial a 115200 baud rate. O protocolo exige a conversão de
	imagens para o formato RGB565 (16 bits) e o envio de um cabeçalho hexadecimal
	(0xef 0xef 0x12) para atualização do frame de imagem.
