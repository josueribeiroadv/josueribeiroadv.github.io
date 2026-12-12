# -*- coding: utf-8 -*-
"""Conteúdo do site Josué Ribeiro Advocacia.

Edite aqui textos, dados de contato, sócios, áreas e artigos.
Depois rode:  python3 _build/build.py
"""
from urllib.parse import quote

# ======================================================================
# CONFIGURAÇÃO GERAL
# ======================================================================
SITE = {
    "name": "Josué Ribeiro Advocacia",
    "short": "Josué Ribeiro",
    # Endereço público do site, SEM barra no final.
    # Quando o domínio próprio estiver ativo, troque por "https://ribeiroeflores.adv.br"
    "url": "https://josueribeiroadv.adv.br",
    "phone_display": "(51) 99522-5270",
    "phone_e164": "+5551995225270",
    "whatsapp": "5551995225270",
    "email": "josueribeiro.advo@gmail.com",
    # E-mail que recebe o formulário (FormSubmit).
    "form_email": "josueribeiro.advo@gmail.com",
    "hours_display": "Segunda a sexta, das 8h às 19h",
    "hours_short": "Seg. a sex., 8h às 19h",
    "city": "Canoas",
    "region": "RS",
    "service_area": "Atendimento online em todo o Brasil",
    # Redes sociais (deixe vazio "" para ocultar)
    "instagram": "https://www.instagram.com/josue_ribeiro.adv/",
    "linkedin": "",
    "facebook": "",
    # Link "Avaliar no Google" do Perfil da Empresa
    "google_review": "https://g.page/r/CfDErI0pDZUdEBM/review",
    # Google Analytics 4: ex. "G-XXXXXXXXXX". Vazio = desativado (sem cookies).
    "ga_id": "",
    # Google Search Console: valor do content da meta tag de verificação. Vazio = não inclui.
    "gsc_verification": "AACEW_XgDkBVcYa0MQdCThOngnohAUZVlZtEPJIdQTA",
    # Mapa: deixe vazio enquanto o atendimento for 100% online.
    "map_embed": "",
    "address": "",
}

WA_DEFAULT = "Olá! Vim pelo site da Josué Ribeiro Advocacia e gostaria de agendar um atendimento."


def wa(msg=WA_DEFAULT):
    return f"https://wa.me/{SITE['whatsapp']}?text={quote(msg)}"


# ======================================================================
# SÓCIOS
# Campos vazios ("" ou []) são ocultados automaticamente na página.
# ======================================================================
PARTNERS = [
    {
        "key": "josue-ribeiro",
        "name": "Josué Ribeiro",
        "role": "Advogado · Fundador",
        "oab": "OAB/RS 143.309",
        "instagram": "josue_ribeiro.adv",
        "photo": "josue",
        "summary": "Advogado fundador do escritório, com atuação pautada na estratégia jurídica, "
                   "na análise técnica e na construção de soluções personalizadas para cada cliente.",
        "bio": [
            "Josué Ribeiro conduz pessoalmente os casos do escritório, do primeiro contato à conclusão. "
            "Sua forma de trabalhar parte de uma escuta atenta: entender o problema por inteiro antes de "
            "propor qualquer caminho.",
            "Sua visão é unir conhecimento técnico, inovação e atendimento humanizado para oferecer uma "
            "experiência jurídica mais eficiente e transparente, com comunicação clara em cada etapa.",
        ],
        "education": [],   # ex.: ["Bacharel em Direito — Universidade X (2015)", "Pós-graduação em ..."]
        "experience": [],  # ex.: ["Advocacia trabalhista desde 2016", ...]
        "areas": ["bancario", "trabalhista", "civil"],
        "highlights": [
            ("Estratégia", "Análise individual de cada caso para definir o caminho jurídico mais adequado."),
            ("Tecnologia", "Atendimento 100% digital, com acompanhamento organizado e ágil."),
            ("Proximidade", "Contato direto com o cliente durante toda a demanda."),
        ],
    },
    {
        "key": "renata-flores",
        "name": "Renata Flores",
        "role": "Advogada",
        "oab": "OAB/RS 135.554",
        "instagram": "renata.floresb",
        "photo": "renata",
        "summary": "Advogada que atua em conjunto com Josué Ribeiro, com atuação humanizada, ética e "
                   "comprometida com os objetivos de cada cliente.",
        "bio": [
            "Renata Flores atua na construção de uma advocacia próxima, em que o cliente entende o que está "
            "acontecendo com o seu caso e participa das decisões importantes.",
            "Sua atuação representa os valores do escritório: ética, dedicação e compromisso na busca pelas "
            "melhores soluções jurídicas, com atenção às particularidades de cada pessoa.",
        ],
        "education": [],
        "experience": [],
        "areas": ["trabalhista", "previdenciario"],
        "highlights": [
            ("Atendimento humanizado", "Escuta atenta e linguagem acessível, sem juridiquês."),
            ("Ética", "Atuação pautada pelo Código de Ética e Disciplina da OAB."),
            ("Compromisso", "Dedicação e acompanhamento em todas as etapas da demanda."),
        ],
    },
]

# ======================================================================
# ÁREAS DE ATUAÇÃO
# ======================================================================
AREAS = [
    {
        "key": "trabalhista",
        "slug": "direito-trabalhista",
        "name": "Direito Trabalhista",
        "short": "Trabalhista",
        "icon": "briefcase",
        "cover": "trabalhista",
        "seo_title": "Advogado Trabalhista Online",
        "description": "Advogado trabalhista online: rescisão, horas extras, insalubridade, acidente de trabalho e "
                       "verbas rescisórias. Atendimento em todo o Brasil com a Josué Ribeiro Advocacia.",
        "card": "Defesa de trabalhadores e empresas em rescisões, horas extras, adicionais e acidentes de trabalho.",
        "lead": "Defesa estratégica dos direitos de trabalhadores e empresas, com análise personalizada de cada situação.",
        "intro": [
            "As relações de trabalho envolvem direitos e deveres que precisam ser respeitados dos dois lados. "
            "Quando algo sai do combinado, como verbas não pagas, jornada excessiva ou uma demissão mal conduzida, "
            "é importante entender exatamente o que a lei garante.",
            "A Josué Ribeiro Advocacia analisa contratos, documentos e a rotina de trabalho para identificar "
            "os direitos envolvidos e construir a solução mais adequada, seja por acordo, seja na Justiça do Trabalho.",
        ],
        "situations": [
            ("Rescisão trabalhista", "Conferência de verbas rescisórias, aviso prévio, FGTS, multa de 40% e seguro-desemprego."),
            ("Horas extras", "Análise da jornada real, do controle de ponto e das diferenças devidas."),
            ("Insalubridade e periculosidade", "Avaliação de atividades expostas a agentes nocivos ou de risco e dos adicionais correspondentes."),
            ("Acidente de trabalho", "Orientação a vítimas de acidentes e doenças ocupacionais: estabilidade, indenizações e benefícios."),
            ("Justa causa", "Análise da validade da dispensa por justa causa e possibilidade de reversão."),
            ("Equiparação salarial", "Diferenças salariais e tratamento desigual entre empregados na mesma função."),
            ("Vínculo de emprego", "Reconhecimento de vínculo em casos de trabalho sem carteira assinada ou \"pejotização\"."),
            ("Assédio no trabalho", "Atuação em situações de assédio moral ou sexual e pedidos de indenização."),
        ],
        "how": [
            ("Entendimento do caso", "Conversamos sobre a sua rotina, o contrato e o que aconteceu."),
            ("Análise de documentos", "Carteira, contracheques, termo de rescisão, FGTS e provas da jornada."),
            ("Cálculo e estratégia", "Estimamos os valores envolvidos e indicamos o melhor caminho: acordo ou ação."),
            ("Acompanhamento", "Conduzimos o caso e informamos você sobre cada andamento."),
        ],
        "faq": [
            ("Qual é o prazo para entrar com uma ação trabalhista?",
             "Em regra, até 2 anos após o fim do contrato de trabalho. Dentro desse prazo, é possível cobrar direitos "
             "referentes aos últimos 5 anos. Por isso, quanto antes a análise for feita, melhor."),
            ("Quais documentos devo separar?",
             "Carteira de trabalho, contracheques, termo de rescisão, extrato do FGTS e qualquer prova da rotina de "
             "trabalho, como mensagens, e-mails, fotos e nomes de testemunhas."),
            ("Preciso ir até o escritório?",
             "Não. Todo o atendimento é online: conversa inicial, envio de documentos e reuniões por vídeo. "
             "Se houver audiência, orientamos você sobre como participar."),
            ("A empresa vai saber que procurei um advogado?",
             "Não. A consulta é protegida pelo sigilo profissional. Nenhuma medida é tomada sem a sua autorização."),
            ("Vocês atendem empresas também?",
             "Sim. Atuamos na defesa de empresas em reclamações trabalhistas e na orientação preventiva sobre "
             "contratações, jornada e desligamentos."),
        ],
        "cta": "Teve algum direito trabalhista desrespeitado?",
    },
    {
        "key": "previdenciario",
        "slug": "direito-previdenciario",
        "name": "Direito Previdenciário",
        "short": "Previdenciário",
        "icon": "shield",
        "cover": "previdenciario",
        "seo_title": "Advogado Previdenciário Online | INSS",
        "description": "Advogado previdenciário online: aposentadoria, benefício negado pelo INSS, auxílio por "
                       "incapacidade, BPC/LOAS e revisões. Atendimento em todo o Brasil.",
        "card": "Aposentadorias, benefícios negados pelo INSS, BPC/LOAS, revisões e planejamento previdenciário.",
        "lead": "Planejamento, orientação e defesa dos seus direitos perante o INSS.",
        "intro": [
            "A aposentadoria e os benefícios previdenciários representam conquistas importantes e, muitas vezes, "
            "a principal fonte de renda de uma família. Um erro no pedido ou no cálculo pode significar anos de "
            "prejuízo.",
            "A Josué Ribeiro Advocacia analisa o histórico contributivo, os documentos e as regras aplicáveis "
            "para buscar o melhor benefício possível, no INSS ou na Justiça Federal.",
        ],
        "situations": [
            ("Aposentadorias", "Análise de requisitos, tempo de contribuição e regras de transição para o melhor benefício."),
            ("Benefício negado", "Recurso administrativo ou ação judicial quando o INSS indefere o pedido."),
            ("Auxílio por incapacidade", "Benefícios por incapacidade temporária ou permanente negados ou cessados."),
            ("Auxílio-acidente", "Indenização mensal para quem teve redução da capacidade de trabalho após um acidente."),
            ("BPC/LOAS", "Benefício assistencial para idosos e pessoas com deficiência que atendem aos requisitos legais."),
            ("Pensão por morte", "Orientação a dependentes sobre o direito à pensão e a documentação necessária."),
            ("Revisões", "Verificação de erros no cálculo de benefícios já concedidos."),
            ("Planejamento previdenciário", "Organização da vida contributiva para se aposentar no melhor momento."),
        ],
        "how": [
            ("Levantamento", "Analisamos o CNIS, carteiras de trabalho e documentos do seu histórico."),
            ("Diagnóstico", "Identificamos o benefício cabível, as regras aplicáveis e eventuais pendências."),
            ("Pedido ou recurso", "Organizamos o requerimento, o recurso ou a ação judicial."),
            ("Acompanhamento", "Monitoramos o processo e mantemos você informado."),
        ],
        "faq": [
            ("O INSS negou meu benefício. Perdi o direito?",
             "Não necessariamente. É possível apresentar recurso administrativo, em regra no prazo de 30 dias, "
             "fazer novo pedido com documentação completa ou buscar a Justiça Federal."),
            ("Quanto tempo de contribuição preciso para receber auxílio por incapacidade?",
             "Em regra, são exigidas 12 contribuições mensais de carência. Há exceções, como em casos de acidente "
             "de qualquer natureza e de algumas doenças graves previstas em lei."),
            ("Posso revisar minha aposentadoria?",
             "Sim, desde que dentro do prazo legal, que em geral é de 10 anos a partir do primeiro pagamento. "
             "Uma análise do cálculo mostra se a revisão vale a pena."),
            ("O que é o CNIS e por que ele é importante?",
             "É o Cadastro Nacional de Informações Sociais, que reúne seus vínculos e contribuições. Erros ou "
             "lacunas no CNIS são uma das causas mais comuns de benefícios negados ou calculados a menor."),
            ("Atendem segurados de outros estados?",
             "Sim. O atendimento é online, e os processos previdenciários tramitam de forma eletrônica, o que "
             "permite atuar em todo o Brasil."),
        ],
        "cta": "O INSS negou seu benefício?",
    },
    {
        "key": "consumidor",
        "slug": "direito-do-consumidor",
        "name": "Direito do Consumidor",
        "short": "Consumidor",
        "icon": "cart",
        "cover": "consumidor",
        "seo_title": "Advogado do Consumidor Online",
        "description": "Advogado do consumidor: cobrança indevida, nome negativado, fraudes bancárias, contratos "
                       "abusivos e indenizações. Atendimento online em todo o Brasil.",
        "card": "Cobranças indevidas, negativação irregular, fraudes bancárias, contratos abusivos e indenizações.",
        "lead": "Proteção dos seus direitos nas relações de consumo e combate às práticas abusivas.",
        "intro": [
            "As relações de consumo fazem parte do dia a dia de todos. Ainda assim, cobranças indevidas, contratos "
            "desproporcionais, falhas em serviços e fraudes causam prejuízos e muita dor de cabeça.",
            "A Josué Ribeiro Advocacia atua para restabelecer o equilíbrio nessas relações, com base no Código "
            "de Defesa do Consumidor, buscando a devolução de valores e a reparação dos danos sofridos.",
        ],
        "situations": [
            ("Cobranças indevidas", "Cobranças sem fundamento, valores incorretos e devolução em dobro do que foi pago."),
            ("Negativação indevida", "Nome incluído indevidamente no SPC ou Serasa e pedido de indenização."),
            ("Fraudes bancárias", "Golpes, transações não reconhecidas e empréstimos não contratados."),
            ("Contratos abusivos", "Cláusulas que geram desequilíbrio ou prejuízo ao consumidor."),
            ("Produtos e serviços", "Produtos com defeito, serviços mal prestados e descumprimento de oferta."),
            ("Planos e operadoras", "Problemas com telefonia, internet, companhias aéreas e prestadores de serviço."),
            ("Indenizações", "Reparação de danos materiais e morais causados ao consumidor."),
        ],
        "how": [
            ("Relato e provas", "Você nos conta o que aconteceu e envia faturas, prints e protocolos."),
            ("Análise jurídica", "Avaliamos os direitos envolvidos e o valor que pode ser pleiteado."),
            ("Tentativa de solução", "Quando adequado, buscamos um acordo antes de ir à Justiça."),
            ("Ação judicial", "Se necessário, ingressamos com a ação e acompanhamos até o fim."),
        ],
        "faq": [
            ("Qual o prazo para reclamar de um produto ou serviço com defeito?",
             "Em regra, 30 dias para produtos e serviços não duráveis e 90 dias para os duráveis, contados da "
             "entrega ou, no caso de vício oculto, do momento em que o defeito aparece."),
            ("Comprei pela internet e me arrependi. Posso devolver?",
             "Sim. Nas compras feitas fora do estabelecimento comercial, como internet e telefone, o consumidor pode "
             "desistir em até 7 dias a partir do recebimento, com devolução dos valores pagos."),
            ("Nome negativado indevidamente gera indenização?",
             "Em regra, sim. A exceção mais comum é quando a pessoa já possuía outra negativação legítima anterior. "
             "Nesse caso, pode ser pedido o cancelamento do registro indevido."),
            ("Paguei uma cobrança indevida. Tenho direito à devolução?",
             "Sim. O Código de Defesa do Consumidor prevê a devolução em dobro do valor pago indevidamente, salvo "
             "engano justificável do fornecedor."),
            ("Fui vítima de golpe envolvendo minha conta bancária. O banco pode ser responsabilizado?",
             "Depende do caso. Os bancos respondem por falhas de segurança na prestação do serviço. Cada situação "
             "precisa ser analisada, por isso é importante registrar a ocorrência e reunir os comprovantes logo."),
        ],
        "cta": "Foi prejudicado como consumidor?",
    },
    {
        "key": "civil",
        "slug": "direito-civil",
        "name": "Direito Civil",
        "short": "Civil",
        "icon": "scale",
        "cover": "civil",
        "seo_title": "Advogado Cível Online | Contratos e Indenizações",
        "description": "Advogado cível online: contratos, indenizações, responsabilidade civil, cobranças e conflitos "
                       "patrimoniais. Atendimento personalizado em todo o Brasil.",
        "card": "Contratos, indenizações, responsabilidade civil, cobranças e conflitos patrimoniais.",
        "lead": "Soluções jurídicas para relações pessoais, contratuais e patrimoniais.",
        "intro": [
            "O Direito Civil está presente nas principais relações da vida cotidiana: um contrato de aluguel, a "
            "compra de um imóvel, um acidente de trânsito, uma dívida que não foi paga.",
            "A Josué Ribeiro Advocacia atua na prevenção e na solução desses conflitos, priorizando caminhos "
            "eficientes, como a negociação e o acordo, sem abrir mão da firmeza quando a via judicial é necessária.",
        ],
        "situations": [
            ("Contratos", "Elaboração, análise e revisão de contratos para dar segurança às partes."),
            ("Indenizações", "Danos materiais e morais decorrentes de situações prejudiciais."),
            ("Responsabilidade civil", "Prejuízos causados por pessoas ou empresas, inclusive acidentes de trânsito."),
            ("Cobranças e obrigações", "Dívidas, pagamentos não realizados e descumprimento de obrigações."),
            ("Locação", "Questões entre locador e locatário: despejo, reajustes, cobrança de aluguéis."),
            ("Conflitos patrimoniais", "Questões envolvendo bens, direitos e relações patrimoniais."),
            ("Negociações e acordos", "Notificações extrajudiciais e acordos formalizados com segurança."),
        ],
        "how": [
            ("Escuta e documentos", "Entendemos os fatos e reunimos contratos, comprovantes e conversas."),
            ("Avaliação de riscos", "Mostramos as possibilidades, os riscos e os custos de cada caminho."),
            ("Solução extrajudicial", "Sempre que possível, buscamos resolver por notificação ou acordo."),
            ("Atuação judicial", "Quando necessário, conduzimos o processo com estratégia e acompanhamento."),
        ],
        "faq": [
            ("Contrato verbal tem validade?",
             "Em muitos casos, sim. O problema costuma ser a prova do que foi combinado. Mensagens, comprovantes de "
             "pagamento e testemunhas ajudam a demonstrar o acordo."),
            ("Qual o prazo para pedir indenização?",
             "Em regra, o prazo para a pretensão de reparação civil é de 3 anos. Alguns casos possuem prazos "
             "específicos, por isso é importante analisar a situação concreta."),
            ("É possível resolver sem entrar na Justiça?",
             "Muitas vezes, sim. Notificações extrajudiciais, negociação e acordos formalizados podem resolver o "
             "conflito de forma mais rápida e econômica."),
            ("Vocês analisam contratos antes da assinatura?",
             "Sim. A revisão prévia é uma das formas mais eficientes de evitar prejuízos e conflitos futuros."),
        ],
        "cta": "Precisa de orientação jurídica?",
    },
    {
        "key": "bancario",
        "slug": "direito-bancario",
        "name": "Direito Bancário",
        "short": "Bancário",
        "icon": "building",
        "cover": "bancario",
        "seo_title": "Advogado Bancário Online | Empréstimos, Dívidas e Golpes",
        "description": "Advogado de direito bancário online: revisão de juros em empréstimos e financiamentos, "
                       "superendividamento, consignado indevido e golpes bancários. Atendimento em todo o Brasil.",
        "card": "Juros abusivos, ações revisionais, superendividamento, consignado indevido e golpes bancários.",
        "lead": "Defesa do cliente bancário diante de juros abusivos, dívidas impagáveis e fraudes.",
        "intro": [
            "Empréstimos, financiamentos, cartões de crédito e consignados fazem parte da vida financeira de "
            "muitas pessoas. Quando os juros fogem da média, surgem descontos que você não reconhece ou a dívida "
            "cresce a ponto de comprometer o básico, é importante saber que existem regras para proteger o cliente.",
            "A Josué Ribeiro Advocacia analisa contratos, extratos e o histórico da dívida para identificar "
            "cobranças abusivas, fraudes e alternativas de negociação, buscando a solução mais adequada, seja por "
            "acordo, seja na Justiça.",
        ],
        "situations": [
            ("Ação revisional", "Revisão de juros e encargos em empréstimos, financiamentos de veículos e cartões."),
            ("Superendividamento", "Repactuação das dívidas preservando o mínimo existencial, conforme a Lei 14.181/2021."),
            ("Consignado indevido", "Descontos em aposentadoria, pensão ou salário de empréstimos não contratados."),
            ("Golpes e fraudes", "Pix, falsa central, boleto falso e transações não reconhecidas."),
            ("Cartão de crédito", "Juros do rotativo, tarifas e cobranças não reconhecidas na fatura."),
            ("Busca e apreensão", "Defesa em atrasos de financiamento de veículo com alienação fiduciária."),
        ],
        "how": [
            ("Análise", "Avaliamos contratos, extratos, faturas e comprovantes para entender a dívida."),
            ("Cálculo", "Comparamos juros e encargos cobrados com a média de mercado e as regras aplicáveis."),
            ("Estratégia", "Definimos o caminho: negociação, reclamação administrativa ou ação judicial."),
            ("Acompanhamento", "Contato direto com o advogado e atualizações claras em cada etapa."),
        ],
        "faq": [
            ("Todo juro alto é abusivo?",
             "Não. Os bancos não têm um teto fixo de juros na maioria dos contratos. A abusividade costuma ser "
             "avaliada comparando a taxa cobrada com a média de mercado divulgada pelo Banco Central para aquele "
             "tipo de operação, além de outros encargos do contrato."),
            ("Posso parar de pagar enquanto discuto a dívida?",
             "Em regra, não é recomendável parar de pagar sem orientação. Deixar de pagar pode gerar negativação, "
             "multa e, em financiamentos com garantia, até a busca e apreensão do bem. Cada caso precisa ser avaliado."),
            ("Caí em um golpe. O banco tem responsabilidade?",
             "Depende das circunstâncias. Os bancos respondem por falhas de segurança em seus serviços, mas a análise "
             "considera como a fraude aconteceu. Agir rápido, registrando contestação no banco e boletim de "
             "ocorrência, aumenta as chances de recuperação."),
            ("O atendimento é só para quem mora no RS?",
             "Não. O atendimento é online, com reuniões por vídeo e envio digital de documentos, para todo o Brasil."),
        ],
        "cta": "Vamos analisar o seu contrato ou a sua dívida?",
    },
]
AREA_BY_KEY = {a["key"]: a for a in AREAS}

# ======================================================================
# PÁGINAS LOCAIS (SEO local: advogado trabalhista por cidade)
# Conteúdo informativo, sem promessa de resultado (Provimento 205/2021).
# ======================================================================
LOCAL_PAGES = [
    {
        "slug": "advogado-trabalhista-nova-santa-rita",
        "area": "trabalhista",
        "city": "Nova Santa Rita",
        "name": "Advogado Trabalhista em Nova Santa Rita",
        "seo_title": "Advogado Trabalhista em Nova Santa Rita",
        "description": "Advogado trabalhista em Nova Santa Rita com atendimento online: rescisão, horas extras, "
                       "FGTS, assédio moral e rescisão indireta. Análise do seu caso por vídeo, sem sair de casa.",
        "lead": "Atendimento trabalhista online para quem mora ou trabalha em Nova Santa Rita, com análise "
                "personalizada do seu caso e reunião por vídeo, sem deslocamento.",
        "intro": [
            "Quem trabalha em Nova Santa Rita e enfrenta problemas como rescisão calculada errada, horas extras "
            "não pagas, FGTS sem depósito ou pressão para pedir demissão nem sempre sabe por onde começar. "
            "A Josué Ribeiro Advocacia atende trabalhadores da cidade de forma 100% online, do primeiro contato "
            "pelo WhatsApp à condução do caso, com documentos enviados por foto ou PDF.",
            "O atendimento é conduzido pessoalmente pelos advogados, com explicação clara de cada etapa, sem "
            "juridiquês. Antes de qualquer medida, analisamos os documentos, os prazos e os caminhos possíveis, "
            "incluindo a tentativa de acordo quando ela é vantajosa para você.",
        ],
        "faq": [
            ("Vocês atendem quem mora em Nova Santa Rita?",
             "Sim. O atendimento é online, por vídeo ou telefone, para trabalhadores de Nova Santa Rita e de "
             "toda a região. Você não precisa se deslocar para a primeira conversa nem para enviar documentos."),
            ("Preciso ir até um escritório para ser atendido?",
             "Não. Todo o atendimento acontece de forma digital: primeiro contato pelo WhatsApp, reunião por "
             "vídeo e documentos por foto ou PDF. Quando o caso exige audiência, orientamos você sobre cada "
             "etapa com antecedência."),
            ("Fui demitido e acho que a rescisão veio errada. O que faço?",
             "Guarde o termo de rescisão, os contracheques e o extrato do FGTS e procure orientação o quanto "
             "antes, porque existem prazos para reclamar. Na análise inicial, conferimos os valores e "
             "explicamos o que pode ser questionado."),
            ("Como são combinados os honorários?",
             "Os honorários são definidos após a análise do caso, com contrato claro e transparente, conforme "
             "as regras da OAB. Você sabe exatamente o que está contratando antes de decidir."),
        ],
        "cta": "Trabalha em Nova Santa Rita e tem uma dúvida trabalhista?",
    },
    {
        "slug": "advogado-trabalhista-canoas",
        "area": "trabalhista",
        "city": "Canoas",
        "name": "Advogado Trabalhista em Canoas",
        "seo_title": "Advogado Trabalhista em Canoas",
        "description": "Advogado trabalhista em Canoas com atendimento online: demissão, verbas rescisórias, "
                       "horas extras, FGTS e assédio moral. Análise do caso por vídeo, direto com os advogados.",
        "lead": "Atendimento trabalhista online para trabalhadores e empresas de Canoas, com estratégia antes "
                "da ação e acompanhamento próximo em cada etapa.",
        "intro": [
            "Canoas concentra indústrias, comércio e serviços, e com isso uma rotina intensa de contratações, "
            "jornadas estendidas e desligamentos. Quando surgem dúvidas sobre verbas rescisórias, banco de "
            "horas, adicional de insalubridade ou justa causa, a análise técnica dos documentos faz diferença "
            "antes de qualquer decisão.",
            "A Josué Ribeiro Advocacia atende Canoas de forma 100% online, com reunião por vídeo, envio de "
            "documentos por foto ou PDF e retorno claro sobre riscos, prazos e caminhos possíveis. O "
            "atendimento é feito pelos próprios advogados, do primeiro contato à solução do caso.",
        ],
        "faq": [
            ("Vocês atendem trabalhadores de Canoas?",
             "Sim. Atendemos Canoas e toda a região metropolitana de forma online, com reunião por vídeo e "
             "acompanhamento digital do caso."),
            ("A empresa quer que eu peça demissão. Preciso aceitar?",
             "Não necessariamente. Quando a empresa comete falta grave, como atraso reiterado de salário, "
             "falta de depósito do FGTS ou assédio moral, pode existir o caminho da rescisão indireta, em "
             "que o trabalhador sai com os direitos de uma demissão sem justa causa. Cada caso exige análise "
             "dos fatos e das provas."),
            ("Quanto tempo tenho para reclamar meus direitos?",
             "Em regra, o trabalhador tem até 2 anos após o fim do contrato para entrar com a reclamação, "
             "podendo cobrar os últimos 5 anos. Como existem exceções, o ideal é buscar orientação logo "
             "após o desligamento."),
            ("Vocês atendem empresas de Canoas também?",
             "Sim. Atuamos na defesa de empresas em reclamações trabalhistas e na prevenção de passivos, com "
             "análise de contratos, jornadas e rotinas internas."),
        ],
        "cta": "Trabalha ou tem empresa em Canoas e precisa de orientação trabalhista?",
    },
    {
        "slug": "advogado-trabalhista-porto-alegre",
        "area": "trabalhista",
        "city": "Porto Alegre",
        "name": "Advogado Trabalhista em Porto Alegre",
        "seo_title": "Advogado Trabalhista em Porto Alegre",
        "description": "Advogado trabalhista em Porto Alegre com atendimento online: rescisão, horas extras, "
                       "FGTS, justa causa e assédio moral. Reunião por vídeo, sem sair de casa ou do trabalho.",
        "lead": "Atendimento trabalhista online para Porto Alegre, com análise documental completa e reunião "
                "por vídeo no horário que cabe na sua rotina.",
        "intro": [
            "Em Porto Alegre, a rotina de quem trabalha em comércio, serviços, saúde, tecnologia ou no setor "
            "público costuma gerar dúvidas recorrentes sobre jornada, horas extras, adicional noturno, "
            "demissão e direitos na rescisão. Entender o que a lei garante, com base nos seus documentos, é "
            "o primeiro passo para decidir com segurança.",
            "A Josué Ribeiro Advocacia atende a capital de forma 100% online: primeiro contato pelo WhatsApp, "
            "análise dos documentos enviados por foto ou PDF e reunião por vídeo com os advogados. Você "
            "recebe uma explicação clara dos caminhos possíveis, dos prazos e dos riscos de cada alternativa.",
        ],
        "faq": [
            ("O atendimento para Porto Alegre é online mesmo?",
             "Sim. Todo o atendimento é digital, com reunião por vídeo e documentos por foto ou PDF. Isso "
             "evita deslocamentos e permite encaixar a conversa na sua rotina de trabalho."),
            ("Não assinei a advertência. Isso pode virar justa causa?",
             "A recusa em assinar uma advertência, por si só, não configura justa causa. A assinatura indica "
             "ciência, não concordância. Se a situação evoluir para uma punição maior, guarde os documentos "
             "e busque orientação."),
            ("Meu FGTS não está sendo depositado. O que posso fazer?",
             "A falta de depósito do FGTS é uma falta grave da empresa e pode fundamentar a rescisão "
             "indireta, além da cobrança dos valores. Consulte o extrato no aplicativo do FGTS e procure "
             "análise do seu caso."),
            ("Vocês atendem casos de assédio moral?",
             "Sim. Analisamos situações de humilhação, perseguição e pressão no ambiente de trabalho, "
             "orientando sobre provas, medidas possíveis e reparação, sempre com sigilo absoluto."),
        ],
        "cta": "Mora ou trabalha em Porto Alegre e tem uma dúvida sobre seus direitos?",
    },
    {
        "slug": "advogado-bancario-nova-santa-rita",
        "area": "bancario",
        "city": "Nova Santa Rita",
        "name": "Advogado Bancário em Nova Santa Rita",
        "seo_title": "Advogado Bancário em Nova Santa Rita",
        "description": "Advogado bancário em Nova Santa Rita com atendimento online: nome negativado, cobrança "
                       "indevida, financiamento de veículo e golpes do Pix. Análise do caso por vídeo.",
        "lead": "Atendimento online para quem mora em Nova Santa Rita e enfrenta problemas com banco, "
                "financeira ou nome negativado, com análise dos documentos antes de qualquer medida.",
        "intro": [
            "Nome sujo por dívida que você não reconhece, parcela de financiamento que não fecha, desconto "
            "no benefício que ninguém autorizou: problemas com bancos e financeiras fazem parte da rotina "
            "de muita gente em Nova Santa Rita, e quase sempre chegam acompanhados de cobrança por telefone "
            "e ameaça de negativação.",
            "A Josué Ribeiro Advocacia atende a cidade de forma 100% online. Você envia os documentos por "
            "foto ou PDF, conversamos por vídeo e explicamos, sem juridiquês, o que pode ser questionado, "
            "quais são os prazos e quais caminhos existem, da reclamação administrativa à ação judicial.",
        ],
        "faq": [
            ("Paguei a dívida e meu nome continua sujo. O que faço?",
             "Depois do pagamento integral ou da primeira parcela do acordo, a empresa tem 5 dias úteis "
             "para retirar seu nome dos cadastros de inadimplentes. Se o prazo passou e a negativação "
             "continua, guarde o comprovante e procure orientação: além da retirada do nome, pode caber "
             "indenização por dano moral."),
            ("Meu carro está com parcelas atrasadas. Posso perder o veículo?",
             "No financiamento com garantia, o atraso pode levar à busca e apreensão do veículo, mas a "
             "empresa precisa cumprir etapas formais antes disso, e existem defesas possíveis conforme o "
             "contrato e os valores cobrados. Não espere a situação avançar: traga o contrato e os boletos "
             "para análise o quanto antes."),
            ("Apareceu um empréstimo consignado que eu não contratei. E agora?",
             "Guarde o extrato do benefício ou da conta mostrando os descontos e registre a contestação no "
             "banco. Descontos sem autorização podem ser anulados, com devolução dos valores e, conforme o "
             "caso, indenização. Analisamos os documentos e orientamos o passo a passo."),
            ("O atendimento para Nova Santa Rita é online?",
             "Sim. Todo o atendimento é digital, com reunião por vídeo e documentos por foto ou PDF. Você "
             "resolve a primeira conversa sem sair de casa."),
        ],
        "cta": "Mora em Nova Santa Rita e tem um problema com banco ou financeira?",
    },
    {
        "slug": "advogado-bancario-canoas",
        "area": "bancario",
        "city": "Canoas",
        "name": "Advogado Bancário em Canoas",
        "seo_title": "Advogado Bancário em Canoas",
        "description": "Advogado bancário em Canoas com atendimento online: nome negativado, juros abusivos, "
                       "financiamento de veículo, consignado e golpes do Pix. Reunião por vídeo.",
        "lead": "Atendimento online para Canoas em disputas com bancos e financeiras, com leitura do "
                "contrato e dos extratos antes de qualquer decisão.",
        "intro": [
            "Em Canoas, com o comércio e os serviços em ritmo intenso, é comum o consumidor se deparar com "
            "cartão estourado, financiamento com juros que não param de subir e cobranças de dívidas já "
            "pagas. Nem toda cobrança é devida, e nem todo contrato precisa ser aceito como está.",
            "A Josué Ribeiro Advocacia atende Canoas de forma 100% online, com análise documental completa: "
            "contrato, extratos, comprovantes e o histórico da cobrança. Você recebe uma explicação clara "
            "do que pode ser revisto, negociado ou levado à Justiça, e dos riscos de cada caminho.",
        ],
        "faq": [
            ("Posso revisar os juros do meu financiamento?",
             "A revisão é possível quando há abusividade comprovável, como juros muito acima da média de "
             "mercado, capitalização indevida ou cobranças não previstas no contrato. A análise do "
             "contrato e do histórico de pagamentos mostra se vale a pena questionar."),
            ("Caí em um golpe do Pix. O banco tem que devolver?",
             "Depende das circunstâncias: falhas de segurança, transações fora do seu padrão e demora no "
             "bloqueio após o aviso podem gerar responsabilidade do banco. Registre o boletim de ocorrência, "
             "avise o banco imediatamente e guarde os protocolos. Analisamos o caso com esses documentos."),
            ("Meu nome foi negativado por uma dívida que não é minha.",
             "Negativação sem dívida ou sem aviso prévio é indevida. Guarde a consulta ao CPF, os protocolos "
             "de reclamação e qualquer documento da suposta dívida. É possível pedir a retirada do nome e, "
             "conforme o caso, indenização por dano moral."),
            ("Vocês atendem quem mora em Canoas sem ir ao escritório?",
             "Sim. O atendimento é 100% online, por vídeo ou telefone, com documentos enviados por foto ou "
             "PDF e acompanhamento digital de cada etapa."),
        ],
        "cta": "Mora em Canoas e precisa resolver um problema com o banco?",
    },
    {
        "slug": "advogado-bancario-porto-alegre",
        "area": "bancario",
        "city": "Porto Alegre",
        "name": "Advogado Bancário em Porto Alegre",
        "seo_title": "Advogado Bancário em Porto Alegre",
        "description": "Advogado bancário em Porto Alegre com atendimento online: nome negativado, cobrança "
                       "indevida, juros do cartão, financiamento e golpes. Análise por vídeo.",
        "lead": "Atendimento online para Porto Alegre em questões bancárias, com análise técnica do "
                "contrato e estratégia antes de qualquer medida.",
        "intro": [
            "Na capital, a relação com bancos e financeiras passa por cartão de crédito, financiamentos, "
            "consignados e contas digitais. Quando surgem cobranças indevidas, juros que fogem do contrato "
            "ou negativação irregular, o primeiro passo é entender exatamente o que foi contratado e o que "
            "está sendo cobrado.",
            "A Josué Ribeiro Advocacia atende Porto Alegre de forma 100% online: você envia contrato, "
            "extratos e comprovantes por foto ou PDF, e conversamos por vídeo. Explicamos os caminhos "
            "possíveis, da negociação à ação judicial, com prazos e riscos de cada alternativa.",
        ],
        "faq": [
            ("O rotativo do cartão virou uma bola de neve. Existe saída?",
             "Desde 2024, os juros do rotativo têm limite legal, e dívidas antigas podem ser renegociadas "
             "ou revistas quando há cobranças abusivas. Traga as faturas e o contrato para avaliarmos o "
             "que pode ser questionado e qual a melhor estratégia de negociação."),
            ("O banco negativou meu nome sem me avisar. Isso pode?",
             "A inscrição em cadastro de inadimplentes exige comunicação prévia ao consumidor. Sem esse "
             "aviso, a negativação pode ser considerada indevida, com direito à retirada do nome e, "
             "conforme o caso, à indenização. Guarde a consulta ao CPF e os registros da cobrança."),
            ("Tenho várias dívidas e não consigo pagar. O que é o superendividamento?",
             "A Lei do Superendividamento permite renegociar o conjunto das dívidas de consumo em um plano "
             "de pagamento que preserve o mínimo para viver. Analisamos suas dívidas e rendas para "
             "verificar se esse caminho se aplica ao seu caso."),
            ("Preciso ir a algum lugar para ser atendido?",
             "Não. O atendimento é online, com reunião por vídeo no horário que cabe na sua rotina e "
             "documentos enviados de forma digital, com sigilo profissional."),
        ],
        "cta": "Mora em Porto Alegre e tem uma dúvida sobre banco ou dívida?",
    },
    {
        "slug": "advogado-consumidor-nova-santa-rita",
        "area": "consumidor",
        "city": "Nova Santa Rita",
        "name": "Advogado do Consumidor em Nova Santa Rita",
        "seo_title": "Advogado do Consumidor em Nova Santa Rita",
        "description": "Advogado do consumidor em Nova Santa Rita com atendimento online: cobrança indevida, "
                       "produto com defeito, compra online e negativação irregular. Análise por vídeo.",
        "lead": "Atendimento online para consumidores de Nova Santa Rita, com orientação clara sobre "
                "seus direitos antes de qualquer reclamação ou ação.",
        "intro": [
            "Produto que chega com defeito, compra online que nunca aparece, cobrança de serviço que você "
            "cancelou: os problemas de consumo em Nova Santa Rita costumam começar com uma reclamação "
            "ignorada pela empresa e a sensação de que não há o que fazer.",
            "A Josué Ribeiro Advocacia atende a cidade de forma 100% online. Analisamos notas, comprovantes "
            "e protocolos, explicamos o que o Código de Defesa do Consumidor garante no seu caso e "
            "indicamos o caminho mais eficiente, da reclamação formal à ação judicial.",
        ],
        "faq": [
            ("Comprei online e quero desistir. Posso devolver?",
             "Nas compras fora da loja física, você tem 7 dias corridos, contados do recebimento, para "
             "desistir e receber o valor de volta, incluindo o frete. Guarde o comprovante da compra e o "
             "registro do pedido de devolução."),
            ("O produto veio com defeito e a loja não resolve.",
             "Para produtos duráveis, o prazo para reclamar é de 90 dias. A empresa tem até 30 dias para "
             "consertar; se não resolver, você pode exigir a troca, o abatimento do preço ou a devolução "
             "do valor pago. Guarde nota fiscal e protocolos de atendimento."),
            ("Estão me cobrando um serviço que já cancelei.",
             "Cobrança por serviço cancelado ou nunca contratado é indevida e pode gerar devolução em "
             "dobro do que foi pago, além de indenização conforme o caso. Reúna o comprovante do "
             "cancelamento e as cobranças recebidas."),
            ("O atendimento é online para quem mora em Nova Santa Rita?",
             "Sim. Você conversa por vídeo ou telefone e envia os documentos por foto ou PDF, sem precisar "
             "se deslocar."),
        ],
        "cta": "Mora em Nova Santa Rita e teve um problema como consumidor?",
    },
    {
        "slug": "advogado-consumidor-canoas",
        "area": "consumidor",
        "city": "Canoas",
        "name": "Advogado do Consumidor em Canoas",
        "seo_title": "Advogado do Consumidor em Canoas",
        "description": "Advogado do consumidor em Canoas com atendimento online: cobrança indevida, planos de "
                       "saúde, compras online, voos e negativação. Reunião por vídeo.",
        "lead": "Atendimento online para consumidores de Canoas, com análise dos documentos e estratégia "
                "proporcional ao tamanho do problema.",
        "intro": [
            "Canoas tem um comércio forte e uma rotina de compras presenciais e online. Com isso vêm também "
            "os atritos: produto com defeito sem troca, voo cancelado sem assistência, plano de saúde "
            "negando cobertura e cobranças que ninguém reconhece.",
            "A Josué Ribeiro Advocacia atende Canoas de forma 100% online, com reunião por vídeo e envio "
            "de documentos por foto ou PDF. Você recebe uma avaliação honesta do caso: o que a lei "
            "garante, o que pode ser resolvido com uma reclamação bem feita e o que vale levar à Justiça.",
        ],
        "faq": [
            ("Meu voo foi cancelado e fiquei sem assistência. Tenho direitos?",
             "Em atrasos e cancelamentos, a companhia deve oferecer assistência material conforme o tempo "
             "de espera e, em muitos casos, reacomodação ou reembolso. Guarde cartões de embarque, "
             "comprovantes de gastos e os comunicados da companhia. Danos morais podem caber conforme o "
             "impacto no seu caso."),
            ("O plano de saúde negou um tratamento. O que posso fazer?",
             "Negativas de cobertura podem ser questionadas quando o tratamento tem prescrição médica e "
             "está dentro das coberturas obrigatórias ou do contrato. Guarde a negativa por escrito, o "
             "relatório médico e o contrato do plano para análise."),
            ("Recebi cobrança de uma compra que não fiz.",
             "Conteste a cobrança por escrito e guarde os protocolos. Se o nome for negativado ou a "
             "cobrança persistir, é possível pedir a anulação da dívida, a retirada da negativação e, "
             "conforme o caso, indenização."),
            ("Preciso sair de Canoas para ser atendido?",
             "Não. Todo o atendimento é online, com reunião por vídeo e acompanhamento digital do caso."),
        ],
        "cta": "Mora em Canoas e precisa de ajuda com um problema de consumo?",
    },
    {
        "slug": "advogado-consumidor-porto-alegre",
        "area": "consumidor",
        "city": "Porto Alegre",
        "name": "Advogado do Consumidor em Porto Alegre",
        "seo_title": "Advogado do Consumidor em Porto Alegre",
        "description": "Advogado do consumidor em Porto Alegre com atendimento online: cobrança indevida, "
                       "compras online, planos de saúde, voos e contratos. Análise por vídeo.",
        "lead": "Atendimento online para Porto Alegre em direito do consumidor, com leitura dos documentos "
                "e explicação clara dos caminhos possíveis.",
        "intro": [
            "Na capital, o consumidor lida com e-commerces, companhias aéreas, planos de saúde, "
            "telecomunicações e serviços por assinatura. Quando a empresa não cumpre o prometido, a "
            "dúvida costuma ser a mesma: vale a pena reclamar, e por onde começar?",
            "A Josué Ribeiro Advocacia atende Porto Alegre de forma 100% online. Analisamos contratos, "
            "notas e protocolos enviados por foto ou PDF e conversamos por vídeo, indicando a medida "
            "adequada para cada situação, sem juridiquês e com sigilo profissional.",
        ],
        "faq": [
            ("A loja não entregou minha compra online. E agora?",
             "Atraso ou falta de entrega gera direito à devolução do valor ou à entrega imediata, conforme "
             "o caso, e danos podem ser indenizáveis quando há prejuízo comprovado. Guarde o pedido, o "
             "comprovante de pagamento e as conversas com a loja."),
            ("Posso cancelar um serviço por assinatura a qualquer momento?",
             "Em regra, sim. Cancelamentos devem ser facilitados pela empresa, e cobranças após o "
             "cancelamento são indevidas. Registre o pedido de cancelamento e guarde o protocolo e a "
             "confirmação."),
            ("Assinei um contrato e me arrependi. Tem como sair?",
             "Depende do tipo de contrato e de como ele foi firmado. Contratos de consumo com cláusulas "
             "abusivas podem ser revistos, e compras fora da loja têm prazo de arrependimento de 7 dias. "
             "Traga o contrato para avaliarmos as saídas possíveis."),
            ("Como funciona o atendimento online?",
             "Primeiro contato pelo WhatsApp, envio dos documentos por foto ou PDF e reunião por vídeo "
             "com os advogados. Você acompanha cada etapa de forma digital."),
        ],
        "cta": "Mora em Porto Alegre e teve um direito de consumidor desrespeitado?",
    },
]

# ======================================================================
# ARTIGOS
# O corpo de cada artigo fica em _build/articles/<slug>.html
# ======================================================================
ARTICLES = [
    {
        "slug": "juros-abusivos-quando-cabe-acao-revisional",
        "body": "juros-abusivos-revisional",
        "title": "Juros abusivos: quando cabe ação revisional?",
        "excerpt": "Entenda quando os juros de empréstimos, financiamentos e cartões podem ser revistos e quais cuidados tomar antes de agir.",
        "category": "bancario",
        "date": "2026-11-27",
        "related": ["superendividamento-como-renegociar-dividas", "atrasei-o-financiamento-do-carro-o-que-pode-acontecer"],
    },
    {
        "slug": "superendividamento-como-renegociar-dividas",
        "body": "superendividamento",
        "title": "Superendividamento: como renegociar dívidas sem comprometer o básico",
        "excerpt": "Conheça a Lei do Superendividamento, a repactuação com todos os credores e a proteção do mínimo existencial.",
        "category": "bancario",
        "date": "2026-11-27",
        "related": ["juros-abusivos-quando-cabe-acao-revisional", "juros-do-cartao-de-credito-o-que-mudou-no-rotativo"],
    },
    {
        "slug": "emprestimo-consignado-que-voce-nao-contratou",
        "body": "consignado-nao-autorizado",
        "title": "Empréstimo consignado que você não contratou: o que fazer?",
        "excerpt": "Descontos indevidos na aposentadoria, pensão ou salário: como identificar, contestar e buscar a devolução dos valores.",
        "category": "bancario",
        "date": "2026-11-27",
        "related": ["cai-em-um-golpe-do-pix-o-banco-tem-que-devolver", "superendividamento-como-renegociar-dividas"],
    },
    {
        "slug": "cai-em-um-golpe-do-pix-o-banco-tem-que-devolver",
        "body": "golpe-pix-banco",
        "title": "Caí em um golpe do Pix. O banco tem que devolver?",
        "excerpt": "O que fazer nas primeiras horas após um golpe, como funciona o MED do Pix e quando o banco pode ser responsabilizado.",
        "category": "bancario",
        "date": "2026-11-27",
        "related": ["emprestimo-consignado-que-voce-nao-contratou", "juros-do-cartao-de-credito-o-que-mudou-no-rotativo"],
    },
    {
        "slug": "juros-do-cartao-de-credito-o-que-mudou-no-rotativo",
        "body": "cartao-rotativo",
        "title": "Juros do cartão de crédito: o que mudou no rotativo?",
        "excerpt": "O limite de juros do rotativo desde 2024, o parcelamento da fatura e as cobranças que podem ser contestadas.",
        "category": "bancario",
        "date": "2026-11-27",
        "related": ["superendividamento-como-renegociar-dividas", "juros-abusivos-quando-cabe-acao-revisional"],
    },
    {
        "slug": "atrasei-o-financiamento-do-carro-o-que-pode-acontecer",
        "body": "financiamento-veiculo-atraso",
        "title": "Atrasei o financiamento do carro. O que pode acontecer?",
        "excerpt": "Como funciona a busca e apreensão na alienação fiduciária, os prazos para pagamento e como se proteger.",
        "category": "bancario",
        "date": "2026-11-27",
        "related": ["juros-abusivos-quando-cabe-acao-revisional", "superendividamento-como-renegociar-dividas"],
    },
    {
        "slug": "horas-extras-como-saber-se-tenho-valores-a-receber",
        "body": "horas-extras",
        "title": "Horas extras: como saber se tenho valores a receber?",
        "excerpt": "Entenda o que conta como hora extra, como funciona o banco de horas e quais provas ajudam a comprovar a jornada.",
        "category": "trabalhista",
        "date": "2026-11-27",
        "related": ["pedido-de-demissao-ou-acordo-qual-a-diferenca", "fui-demitido-quais-sao-meus-direitos"],
    },
    {
        "slug": "pedido-de-demissao-ou-acordo-qual-a-diferenca",
        "body": "pedido-demissao-acordo",
        "title": "Pedido de demissão ou acordo: qual a diferença?",
        "excerpt": "Compare os direitos no pedido de demissão, no acordo com a empresa e na rescisão indireta antes de deixar o emprego.",
        "category": "trabalhista",
        "date": "2026-11-27",
        "related": ["fui-demitido-quais-sao-meus-direitos", "horas-extras-como-saber-se-tenho-valores-a-receber"],
    },
    {
        "slug": "auxilio-doenca-quem-tem-direito",
        "body": "auxilio-doenca",
        "title": "Auxílio-doença: quem tem direito e como pedir?",
        "excerpt": "Requisitos do benefício por incapacidade temporária, documentos médicos importantes e o que fazer se o INSS negar.",
        "category": "previdenciario",
        "date": "2026-11-27",
        "related": ["inss-negou-meu-beneficio-o-que-fazer", "bpc-loas-quem-pode-receber"],
    },
    {
        "slug": "bpc-loas-quem-pode-receber",
        "body": "bpc-loas",
        "title": "BPC/LOAS: quem pode receber o benefício?",
        "excerpt": "Saiba quem tem direito ao benefício assistencial de um salário mínimo, como funciona o critério de renda e o CadÚnico.",
        "category": "previdenciario",
        "date": "2026-11-27",
        "related": ["inss-negou-meu-beneficio-o-que-fazer", "auxilio-doenca-quem-tem-direito"],
    },
    {
        "slug": "compras-online-arrependimento-troca-e-defeito",
        "body": "compras-online",
        "title": "Compras online: arrependimento, troca e produto com defeito",
        "excerpt": "Conheça o prazo de 7 dias para desistir, o que fazer com produtos defeituosos e como agir quando a entrega não acontece.",
        "category": "consumidor",
        "date": "2026-11-27",
        "related": ["cobranca-indevida-gera-indenizacao", "voo-atrasado-ou-cancelado-quais-sao-seus-direitos"],
    },
    {
        "slug": "voo-atrasado-ou-cancelado-quais-sao-seus-direitos",
        "body": "voo-atrasado-cancelado",
        "title": "Voo atrasado ou cancelado: quais são seus direitos?",
        "excerpt": "Assistência material, reacomodação, reembolso e quando pode haver indenização em atrasos e cancelamentos de voos.",
        "category": "consumidor",
        "date": "2026-11-27",
        "related": ["compras-online-arrependimento-troca-e-defeito", "cobranca-indevida-gera-indenizacao"],
    },
    {
        "slug": "inventario-em-cartorio-como-funciona",
        "body": "inventario-cartorio",
        "title": "Inventário em cartório: como funciona?",
        "excerpt": "Quando o inventário pode ser feito em cartório, quais documentos são necessários e por que é importante observar os prazos.",
        "category": "civil",
        "date": "2026-11-27",
        "related": ["contratos-por-que-a-analise-juridica-e-importante", "quando-procurar-um-advogado"],
    },
    {
        "slug": "fui-demitido-quais-sao-meus-direitos",
        "body": "demissao-direitos",
        "old": "artigo-demissao-direitos.html",
        "title": "Fui demitido. Quais são meus direitos?",
        "excerpt": "Entenda quais verbas podem ser devidas após o fim do contrato de trabalho e quais cuidados tomar nesse momento.",
        "category": "trabalhista",
        "date": "2026-09-23",
        "related": ["inss-negou-meu-beneficio-o-que-fazer", "quando-procurar-um-advogado"],
    },
    {
        "slug": "inss-negou-meu-beneficio-o-que-fazer",
        "body": "inss-negou-beneficio",
        "old": "artigo-inss-negou-beneficio.html",
        "title": "INSS negou meu benefício. O que fazer?",
        "excerpt": "Conheça os caminhos possíveis quando um benefício previdenciário é indeferido pelo INSS.",
        "category": "previdenciario",
        "date": "2026-09-23",
        "related": ["fui-demitido-quais-sao-meus-direitos", "quando-procurar-um-advogado"],
    },
    {
        "slug": "cobranca-indevida-gera-indenizacao",
        "body": "cobranca-indevida",
        "old": "artigo-cobranca-indevida.html",
        "title": "Cobrança indevida gera indenização?",
        "excerpt": "Saiba quais são os direitos do consumidor diante de cobranças abusivas, negativação irregular ou serviços inadequados.",
        "category": "consumidor",
        "date": "2026-09-23",
        "related": ["contratos-por-que-a-analise-juridica-e-importante", "quando-procurar-um-advogado"],
    },
    {
        "slug": "contratos-por-que-a-analise-juridica-e-importante",
        "body": "analise-de-contratos",
        "old": "artigo-analise-de-contratos.html",
        "title": "Contratos: por que a análise jurídica é importante?",
        "excerpt": "Entenda como uma análise preventiva pode evitar problemas futuros e proteger seus direitos.",
        "category": "civil",
        "date": "2026-09-23",
        "related": ["juros-abusivos-quando-cabe-acao-revisional", "cobranca-indevida-gera-indenizacao"],
    },
    {
        "slug": "quando-procurar-um-advogado",
        "body": "quando-procurar-advogado",
        "old": "artigo-quando-procurar-advogado.html",
        "title": "Quando procurar um advogado?",
        "excerpt": "A orientação jurídica no momento certo pode evitar prejuízos e levar a soluções mais eficientes.",
        "category": "orientacao",
        "date": "2026-09-23",
        "related": ["contratos-por-que-a-analise-juridica-e-importante", "cobranca-indevida-gera-indenizacao"],
    },
    {
        "slug": "rescisao-indireta-quando-a-empresa-descumpre-o-contrato",
        "body": "rescisao-indireta",
        "title": "Rescisão indireta: quando a empresa descumpre o contrato",
        "excerpt": "Salário atrasado, FGTS não depositado e rigor excessivo podem dar ao trabalhador o direito de encerrar o contrato sem pedir demissão. Entenda quando cabe e quais são os direitos.",
        "category": "trabalhista",
        "date": "2026-12-12",
        "author": "josue-ribeiro",
        "related": ["fui-demitido-quais-sao-meus-direitos", "pedido-de-demissao-ou-acordo-qual-a-diferenca"],
    },
    {
        "slug": "nome-negativado-qual-o-prazo-para-limpar",
        "body": "nome-negativado",
        "title": "Nome negativado: qual o prazo para limpar depois de pagar?",
        "excerpt": "Depois do pagamento ou da primeira parcela do acordo, a empresa tem 5 dias úteis para retirar o nome dos cadastros. Saiba o que fazer quando o prazo passa.",
        "category": "consumidor",
        "date": "2026-12-12",
        "author": "josue-ribeiro",
        "related": ["cobranca-indevida-gera-indenizacao", "superendividamento-como-renegociar-dividas"],
    },
]

# Autor padrão dos artigos (pode ser trocado por artigo com "author": "josue-ribeiro")
DEFAULT_AUTHOR = {"name": "Equipe Josué Ribeiro Advocacia", "url": "/socios/"}

CATEGORIES = {
    "trabalhista": {"label": "Direito Trabalhista", "cover": "trabalhista"},
    "previdenciario": {"label": "Direito Previdenciário", "cover": "previdenciario"},
    "consumidor": {"label": "Direito do Consumidor", "cover": "consumidor"},
    "civil": {"label": "Direito Civil", "cover": "civil"},
    "bancario": {"label": "Direito Bancário", "cover": "bancario"},
    "orientacao": {"label": "Orientação Jurídica", "cover": "advocacia"},
}

for _a in ARTICLES:
    _c = CATEGORIES[_a["category"]]
    _a["category_label"] = _c["label"]
    _a["cover"] = _c["cover"]

for _ar in AREAS:
    _ar["wa"] = wa(f"Olá! Vim pela página de {_ar['name']} do site da Josué Ribeiro Advocacia e gostaria de uma análise do meu caso.")
