"""Conteúdo do perfil. Para mudar um projeto, mude aqui e rode: python scripts/gerar.py"""

LINKS = {
    "portfolio": "https://viniciusfernandes-dev.netlify.app/",
    "linkedin": "https://www.linkedin.com/in/sevinicius/",
    "instagram": "https://www.instagram.com/_.vinics/",
    "whatsapp": "https://wa.me/5562994853730?text=Ol%C3%A1%2C%20Vinicius!%20Vi%20seu%20GitHub%20e%20quero%20conversar%20sobre%20um%20projeto.",
}

# status -> cor do ponto
STATUS = {
    "em produção": "olive", "no ar": "olive", "em uso": "olive", "público": "olive",
    "funcional": "amber", "alpha": "amber", "em testes": "amber", "MVP": "amber",
    "pré-alpha": "steel", "em desenvolvimento": "steel",
}

# slug, nome, tipo, status, frase, fluxo, stack, link público (ou None)
PROPRIOS = [
    ("wiztime", "WizTime", "sou sócio e dono", "em produção",
     "Gestão empresarial modular que atende de barbearias a operações de telemarketing: agenda com vários profissionais, atendimento no WhatsApp que marca horário sozinho, financeiro, caixa, clientes e relatórios.",
     ["agenda", "WhatsApp", "financeiro", "relatórios"], "NestJS · PostgreSQL · React", "https://wiztime.com.br"),
    ("engrama", "Engrama", "produto próprio", "alpha",
     "Memória para as IAs que você já usa: lembra decisões, clientes e projetos sem você explicar tudo de novo a cada conversa.",
     ["conversa", "memória", "contexto"], "Node.js · PostgreSQL · MCP", None),
    ("delegaai", "DelegaAí", "produto próprio", "pré-alpha",
     "Você delega, ele entrega: monta uma equipe de agentes de IA que planeja, testa antes do código e devolve a tarefa pronta para revisar.",
     ["pedido", "plano", "teste", "código", "revisão"], "Node.js · Playwright", None),
    ("live-clipe", "Live Clipe", "projeto próprio", "em uso",
     "Assiste lives da Twitch e do YouTube, acha os momentos em que o público mais reage e publica o corte vertical com legenda.",
     ["live", "melhor momento", "corte", "publica"], "Python · ffmpeg · Whisper", None),
    ("vinis-maker", "Vini’s Maker", "gerador de reels", "funcional",
     "Eu dou o tema e o reel sai pronto: roteiro com IA, voz clonada, legenda palavra por palavra e post agendado.",
     ["tema", "roteiro", "voz", "vídeo"], "Python · Remotion · Whisper", None),
    ("vini-live", "Vini Live", "projeto próprio", "em desenvolvimento",
     "Lives automáticas no TikTok com um personagem robô em 3D que chama cada pessoa do chat pelo nome e reage aos presentes.",
     ["chat", "IA", "voz", "palco 3D"], "TypeScript · Fastify · Three.js", None),
    ("social-hub", "Vini Social Mídia", "produto próprio", "em desenvolvimento",
     "Painel multi-cliente que agenda e publica posts no Instagram, TikTok e YouTube e analisa as campanhas do Meta Ads.",
     ["post", "agenda", "publica", "métricas"], "TypeScript · React · PostgreSQL", None),
    ("radar-cursos", "Radar de Cursos", "projeto próprio", "no ar",
     "Acha cursos gratuitos de IA e programação com certificado e monta a semana para fechar as horas complementares.",
     ["busca", "plano", "progresso"], "TypeScript · Netlify Functions", "https://radar-cursos.netlify.app"),
    ("apuracao", "Apuração ao Vivo", "projeto próprio", "no ar",
     "Resultado das eleições 2026 em tempo real com os dados oficiais do TSE: país, estado, cidade e mapa.",
     ["TSE", "estado", "cidade", "mapa"], "JavaScript · Netlify", "https://apuracao-ao-vivo-803.netlify.app"),
    ("gestor-ia", "Gestor IA", "código aberto", "público",
     "Gestão para autônomos e pequenas empresas: analisa reuniões e mantém uma ficha viva de cada cliente, tudo no seu computador.",
     ["reunião", "ficha do cliente", "painel"], "Node.js · SQLite", "https://github.com/sevinicius/gestor-ia"),
]

CLIENTES = [
    ("obra-digital", "Obra Digital", "MNS Engenharia", "em produção",
     "App de campo e painel de gestão de obras de torres de telecom: cada foto e cada etapa com dono, data e lugar.",
     ["equipe em campo", "app", "painel web", "gestão"], "NestJS · PostgreSQL · React Native", None),
    ("prato-esperto", "Prato Esperto", "app de assinatura", "no ar",
     "Cardápio saudável que cabe no bolso: semana planejada, lista de compras com preço e receitas com macros.",
     ["quiz", "cardápio", "compras", "receitas"], "Next.js · Supabase", "https://pratoesperto.netlify.app"),
    ("vida-nova", "Vida Nova Social Mídia", "Igreja Vida Nova", "MVP",
     "Estação de mídia da igreja: separa, edita e corta as fotos e os vídeos do culto para feed, story e reels, com aprovação humana.",
     ["culto", "triagem", "edição", "aprovação"], "Python · ffmpeg", None),
    ("prospector", "Prospector de Sites", "plugin para agência", "público",
     "Acha no Google Maps negócios bem avaliados com site ruim, refaz a página com cara premium e prepara a oferta.",
     ["achou", "refez", "publicou", "ofertou"], "HTML · Google Sheets", "https://github.com/sevinicius/PROSPECTOR-DE-SITES"),
]

# nome, segmento, cidade, link
SITES = [
    ("Juca Auto Imports", "peças importadas, com painel do lojista", "Brasília-DF", "https://jucaautoimports.netlify.app"),
    ("Shopping Car Tuning", "peças de tuning e agenda do lava-jato", "Anápolis-GO", "https://shoppingcartuning.netlify.app"),
    ("Senna Pneus", "rodas, pneus e centro automotivo", "Anápolis-GO", "https://sennapneus.netlify.app"),
    ("BMO Perfumes", "catálogo de perfumes árabes e nicho", "Anápolis-GO", "https://bmoperfumes.netlify.app"),
]

STACK = [
    ("linguagens", ["typescript", "javascript", "python", "openjdk:Java", "dart"]),
    ("back-end", ["nodedotjs", "nestjs", "fastify", "spring", "fastapi", "redis"]),
    ("front e mobile", ["react", "nextdotjs", "angular", "vite", "expo:React Native", "flutter", "threedotjs"]),
    ("dados", ["postgresql", "sqlite", "supabase", "prisma"]),
    ("ia e mídia", ["modelcontextprotocol:MCP", "ollama", "lucide-audio-lines:Whisper", "ffmpeg", "lucide-clapperboard:Remotion"]),
    ("entrega", ["docker", "githubactions", "lucide-flask-conical:Playwright", "vitest", "netlify"]),
]

LINHA_DO_TEMPO = [
    ("2023", "UniEVANGÉLICA", "Começo o Bacharelado em Engenharia de Software."),
    ("dez/2025", "Alfasu · GMT Admin", "Full stack em gestão de consignado e pagamentos."),
    ("jul/2026", "MNS Engenharia", "Freela que virou a Obra Digital, app e painel de obras."),
    ("2026", "WizTime", "Sócio e dono do sistema de gestão empresarial."),
    ("2026", "Faculdade concluída", "Engenharia de Software na UniEVANGÉLICA."),
    ("jan/2027", "Formatura", "Colação de grau na UniEVANGÉLICA."),
]
