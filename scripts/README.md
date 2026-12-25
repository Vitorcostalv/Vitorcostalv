# Arte do perfil: Orbital Lab

As duas cenas são ilustrações originais geradas por código. Não dependem de APIs, GPU, serviços de IA, bibliotecas JavaScript em tempo de execução ou imagens de terceiros.

## Reproduzir localmente

Python 3.11+ com `numpy` e `Pillow`. Os comandos usam um ambiente virtual para manter as dependências isoladas.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r scripts/requirements-profile.txt
python scripts/render_profile_space.py
```

O script usa NumPy para cores, iluminação e órbitas; Pillow desenha as naves, composição e GIF. As fontes DejaVu são opcionais; se não disponíveis, Pillow usa fonte padrão. O resultado é gravado em `assets/profile-space/`, em 960 × 270, com 48 quadros por animação, repetição contínua e versão estática correspondente. A paleta compartilhada reduz cintilação e tamanho de arquivo.

- `flight-deck`: formação orbital de três naves com movimento e rotas de voo.
- `signal-path`: nave orbitando o relé e pulsos em uma rede de conexões.

O GitHub renderiza GIFs e Markdown, não JavaScript arbitrário; as animações são exportadas previamente. A tag `picture` oferece a imagem estática para clientes que respeitam a preferência por movimento reduzido. Antes de publicar, abra ambos os GIFs, verifique a primeira/última transição, o tamanho no celular e a legibilidade da stack no README. Não é necessário alterar a hospedagem do portfólio ou contratar serviços.

