# -*- coding: utf-8 -*-
"""Conteúdo dos guias. Edite aqui e rode: python3 ferramentas/gerar_guias.py

Cada guia segue o formato que as IAs mais citam: pergunta no título,
resposta direta logo no início, explicação em tópicos, base legal
nomeada e perguntas frequentes.
"""

GUIAS = [
    {
        "slug": "voo-cancelado-ou-atrasado-direitos",
        "categoria": "Passagens aéreas",
        "titulo": "Voo cancelado ou atrasado: quais são os meus direitos?",
        "title": "Voo cancelado ou atrasado: direitos do passageiro e indenização",
        "descricao": "O que a companhia aérea deve oferecer em caso de atraso, cancelamento ou overbooking, segundo a Resolução 400 da ANAC, e quando cabe indenização.",
        "resposta": "Pela Resolução 400/2016 da ANAC, a companhia aérea deve dar assistência material conforme o tempo de espera: comunicação a partir de 1 hora, alimentação a partir de 2 horas e hospedagem e transporte a partir de 4 horas, quando houver pernoite. Em atraso acima de 4 horas, cancelamento ou overbooking, o passageiro escolhe entre reacomodação, reembolso integral ou outra modalidade de transporte. A indenização por danos morais depende da comprovação de prejuízo concreto.",
        "secoes": [
            ("Assistência material: o que a companhia deve oferecer", """
<ul>
<li><strong>A partir de 1 hora de atraso:</strong> meios de comunicação, como internet e telefone.</li>
<li><strong>A partir de 2 horas:</strong> alimentação, como voucher ou refeição.</li>
<li><strong>A partir de 4 horas:</strong> hospedagem, se houver necessidade de pernoite, e transporte de ida e volta.</li>
</ul>
<p>A assistência é devida mesmo que o atraso seja causado por mau tempo ou por problema operacional.</p>"""),
            ("Reacomodação, reembolso ou outro transporte", """
<p>Quando o atraso passa de 4 horas, ou quando há cancelamento ou preterição de embarque (overbooking), o passageiro tem o direito de escolher entre:</p>
<ul>
<li>reacomodação no próximo voo disponível, inclusive de outra companhia, ou em data de sua conveniência;</li>
<li>reembolso integral, incluindo a tarifa de embarque;</li>
<li>execução do serviço por outra modalidade de transporte.</li>
</ul>"""),
            ("Overbooking gera compensação imediata", """
<p>Se o passageiro for impedido de embarcar por excesso de reservas, a companhia deve pagar compensação financeira imediata de 250 DES em voos domésticos e 500 DES em voos internacionais (art. 24 da Resolução 400/2016). Esse valor não impede o pedido de indenização na Justiça.</p>"""),
            ("Quando cabe indenização por danos morais", """
<p>Desde a Lei 14.034/2020, que incluiu o art. 251-A no Código Brasileiro de Aeronáutica, o dano moral por atraso ou cancelamento <strong>não é presumido</strong>: o passageiro precisa demonstrar o prejuízo concreto. Exemplos: perda de compromisso importante, de conexão, de diária de hotel, de dias de viagem, ou falta de assistência durante a espera.</p>
<p>Em voos internacionais, os danos materiais seguem os limites da Convenção de Montreal (STF, Tema 210). Já os danos morais não se submetem a esses limites (STF, Tema 1.240).</p>"""),
            ("Provas que você deve guardar", """
<ul>
<li>bilhete, cartão de embarque e e-mails da companhia;</li>
<li>prints do painel do aeroporto ou do aplicativo mostrando o atraso;</li>
<li>notas fiscais de alimentação, transporte e hospedagem;</li>
<li>comprovantes do compromisso perdido, como reserva de hotel, ingresso ou convite;</li>
<li>números de protocolo de atendimento.</li>
</ul>"""),
        ],
        "base_legal": [
            "Resolução ANAC nº 400/2016, arts. 20 a 28",
            "Código Brasileiro de Aeronáutica, art. 251-A (Lei 14.034/2020)",
            "Código de Defesa do Consumidor, arts. 6º, VI, e 14",
            "STF, Temas 210 e 1.240 (voos internacionais)",
        ],
        "faq": [
            ("Atraso por mau tempo dá direito a alguma coisa?", "Sim. Mesmo em caso de mau tempo, a companhia deve prestar assistência material e oferecer reacomodação ou reembolso. A indenização por danos morais, porém, depende da análise do caso e da prova do prejuízo."),
            ("Qual o prazo para pedir indenização por voo doméstico?", "Em geral, aplica-se o prazo de 5 anos do Código de Defesa do Consumidor (art. 27) para voos domésticos. Em voos internacionais, a Convenção de Montreal prevê prazo de 2 anos para danos materiais. Por segurança, procure orientação o quanto antes."),
            ("Preciso de advogado para entrar com a ação?", "No Juizado Especial Cível, causas de até 20 salários mínimos podem ser propostas sem advogado. Ainda assim, a orientação jurídica ajuda a reunir as provas certas e a definir o valor do pedido."),
        ],
    },
    {
        "slug": "bagagem-extraviada-ou-danificada",
        "categoria": "Passagens aéreas",
        "titulo": "Bagagem extraviada ou danificada: o que fazer e qual o prazo?",
        "title": "Bagagem extraviada ou danificada: prazos, direitos e indenização",
        "descricao": "Passo a passo para quem teve a mala extraviada, violada ou danificada em voo, com os prazos da Resolução 400 da ANAC.",
        "resposta": "Registre a reclamação na companhia aérea ainda no aeroporto. A empresa tem até 7 dias para devolver a bagagem em voos domésticos e até 21 dias em voos internacionais. Se não devolver nesse prazo, deve indenizar o passageiro em até 7 dias. Em caso de dano ou violação, o protesto deve ser feito em até 7 dias após o recebimento da mala.",
        "secoes": [
            ("Passo a passo imediato", """
<ol>
<li>Antes de sair da sala de desembarque, procure o balcão da companhia e registre o Relatório de Irregularidade de Bagagem (RIB). Ele também pode ser feito depois, por escrito.</li>
<li>Guarde o comprovante de despacho (etiqueta) e o número do protocolo.</li>
<li>Guarde as notas fiscais de tudo o que precisar comprar enquanto estiver sem a mala.</li>
<li>Faça uma lista dos itens que estavam na bagagem, com fotos e notas, se tiver.</li>
</ol>"""),
            ("Prazos que a companhia deve cumprir", """
<ul>
<li><strong>Voo doméstico:</strong> até 7 dias para localizar e entregar a bagagem.</li>
<li><strong>Voo internacional:</strong> até 21 dias.</li>
<li><strong>Depois disso:</strong> indenização em até 7 dias.</li>
<li>Despesas de primeira necessidade feitas fora do domicílio devem ser ressarcidas.</li>
</ul>"""),
            ("Mala danificada ou violada", """
<p>Se a bagagem chegar danificada ou com itens faltando, o passageiro deve fazer o protesto junto à companhia em até 7 dias do recebimento. Fotografe a mala e o conteúdo antes de descartar qualquer coisa.</p>"""),
            ("Danos materiais e morais", """
<p>Os danos materiais correspondem aos bens perdidos e às despesas extras. Em voos internacionais, eles seguem os limites da Convenção de Montreal (STF, Tema 210), salvo declaração especial de valor. O dano moral depende das circunstâncias: por exemplo, ficar dias sem roupas e itens pessoais durante uma viagem, ou perder objetos de valor afetivo.</p>"""),
        ],
        "base_legal": [
            "Resolução ANAC nº 400/2016, art. 32",
            "Código de Defesa do Consumidor, art. 14",
            "Convenção de Montreal, arts. 17 a 22 (voos internacionais)",
        ],
        "faq": [
            ("A companhia pode exigir nota fiscal de tudo que estava na mala?", "Não necessariamente. A prova pode ser feita por outros meios, como fotos, listas, depoimento e a compatibilidade dos itens com o tipo de viagem. As notas ajudam, mas a falta delas não impede o pedido."),
            ("Fiz o registro só depois de sair do aeroporto. Perdi o direito?", "Não. O registro pode ser feito depois, por escrito, dentro dos prazos da ANAC. O ideal, porém, é registrar ainda no aeroporto."),
        ],
    },
    {
        "slug": "nome-negativado-indevidamente",
        "categoria": "Bancos e crédito",
        "titulo": "Nome negativado indevidamente: o que fazer e cabe indenização?",
        "title": "Nome negativado indevidamente no Serasa ou SPC: direitos e indenização",
        "descricao": "Quando a negativação é indevida, como retirar o nome dos cadastros de inadimplentes e quando há direito a indenização por dano moral.",
        "resposta": "A negativação é indevida quando a dívida já foi paga, não existe, não é sua (por exemplo, em caso de fraude) ou quando não houve notificação prévia. Nesses casos, é possível pedir a retirada imediata do nome e indenização por danos morais, que o STJ considera presumida. A exceção é quem já tinha outra negativação legítima ao mesmo tempo (Súmula 385 do STJ).",
        "secoes": [
            ("Quando a negativação é indevida", """
<ul>
<li>a dívida já foi paga ou renegociada e mesmo assim o nome foi incluído;</li>
<li>a dívida não existe ou tem valor diferente do real;</li>
<li>o contrato foi feito por terceiro, com seus dados (fraude);</li>
<li>não houve comunicação prévia por escrito antes da inclusão (art. 43, §2º, do CDC);</li>
<li>a dívida já ultrapassou 5 anos (art. 43, §1º, do CDC).</li>
</ul>"""),
            ("Depois de pagar, em quanto tempo o nome deve sair?", """
<p>O credor tem <strong>5 dias úteis</strong>, contados do pagamento, para pedir a exclusão do registro (Súmula 548 do STJ). Se não fizer isso, a manutenção do nome passa a ser indevida.</p>"""),
            ("Indenização por dano moral", """
<p>O STJ entende que a inscrição indevida gera dano moral presumido, sem necessidade de provar abalo concreto. A <strong>Súmula 385</strong> afasta a indenização quando a pessoa já possuía outra anotação legítima no momento da inclusão, mas o direito ao cancelamento do registro indevido continua existindo.</p>"""),
            ("Documentos importantes", """
<ul>
<li>consulta atualizada ao Serasa, SPC ou Boa Vista, com data;</li>
<li>comprovante de pagamento ou prova de que a dívida não é sua;</li>
<li>protocolos de reclamação na empresa, no Consumidor.gov.br ou no Procon;</li>
<li>boletim de ocorrência, em caso de fraude.</li>
</ul>"""),
        ],
        "base_legal": [
            "Código de Defesa do Consumidor, art. 43",
            "STJ, Súmula 385 (anotação preexistente)",
            "STJ, Súmula 359 (notificação prévia pelo órgão mantenedor)",
            "STJ, Súmula 548 (prazo de 5 dias úteis para exclusão)",
        ],
        "faq": [
            ("Posso pedir uma liminar para tirar o nome logo?", "Sim. Quando há prova suficiente de que a dívida é indevida, é possível pedir tutela de urgência para a retirada imediata do nome enquanto o processo corre."),
            ("Fui negativado por uma dívida de fraude. O que faço primeiro?", "Registre boletim de ocorrência, conteste a dívida por escrito junto à empresa e guarde os protocolos. Esses documentos fortalecem o pedido de retirada e de indenização."),
        ],
    },
    {
        "slug": "cobranca-indevida-devolucao-em-dobro",
        "categoria": "Bancos e crédito",
        "titulo": "Cobrança indevida: tenho direito à devolução em dobro?",
        "title": "Cobrança indevida e devolução em dobro: como funciona pelo CDC",
        "descricao": "Tarifas, seguros e serviços não contratados, descontos no benefício ou na conta: quando o consumidor recebe o valor em dobro.",
        "resposta": "Sim, em regra. Pelo art. 42, parágrafo único, do Código de Defesa do Consumidor, quem paga uma cobrança indevida tem direito a receber o dobro do valor pago, com correção e juros. A exceção é o engano justificável. O STJ firmou que a devolução em dobro não depende de prova de má-fé, bastando que a cobrança contrarie a boa-fé objetiva.",
        "secoes": [
            ("Exemplos comuns de cobrança indevida", """
<ul>
<li>seguro, título de capitalização ou pacote de tarifas não contratado;</li>
<li>desconto de empréstimo ou cartão consignado que você não pediu;</li>
<li>serviço de telefonia ou internet cobrado após o cancelamento;</li>
<li>cobrança de valor acima do contratado;</li>
<li>assinaturas e serviços digitais não autorizados.</li>
</ul>"""),
            ("Devolução em dobro: o que diz o STJ", """
<p>No julgamento do EAREsp 676.608/RS, a Corte Especial do STJ decidiu que a repetição em dobro é cabível quando a cobrança indevida for contrária à boa-fé objetiva, <strong>independentemente da intenção</strong> do fornecedor. O entendimento tem modulação de efeitos para algumas situações, por isso cada caso precisa ser analisado.</p>"""),
            ("Cobrança sem pagamento não gera dobro", """
<p>A devolução em dobro exige que o valor tenha sido efetivamente <strong>pago</strong>. Se houve só a cobrança, é possível pedir a declaração de inexistência do débito e, conforme o caso, indenização por danos morais.</p>"""),
            ("Como agir", """
<ol>
<li>Reúna faturas e extratos que mostrem os descontos.</li>
<li>Peça o cancelamento e o estorno por escrito e anote o protocolo.</li>
<li>Registre reclamação no Consumidor.gov.br ou no Procon.</li>
<li>Se não houver solução, avalie a ação judicial com um advogado.</li>
</ol>"""),
        ],
        "base_legal": [
            "Código de Defesa do Consumidor, arts. 39, III, e 42, parágrafo único",
            "STJ, EAREsp 676.608/RS (Corte Especial)",
        ],
        "faq": [
            ("Descontaram valores do meu benefício do INSS sem autorização. Posso reaver?", "Sim. Descontos de associações, seguros ou empréstimos não autorizados no benefício podem ser contestados, com pedido de devolução dos valores e, conforme o caso, indenização."),
            ("Até quantos anos para trás posso cobrar?", "O prazo depende da natureza da cobrança e do entendimento aplicável ao caso. Em muitos casos de cobranças bancárias e de consumo, é possível recuperar valores de vários anos. Por isso vale analisar os extratos completos."),
        ],
    },
    {
        "slug": "golpe-pix-fraude-bancaria-responsabilidade-do-banco",
        "categoria": "Bancos e crédito",
        "titulo": "Caí em golpe do Pix ou tive fraude na conta: o banco é responsável?",
        "title": "Golpe do Pix e fraude bancária: quando o banco deve ressarcir",
        "descricao": "Responsabilidade dos bancos por fraudes, Súmula 479 do STJ, Mecanismo Especial de Devolução do Pix e o que fazer logo após o golpe.",
        "resposta": "Os bancos respondem, independentemente de culpa, por danos causados por fraudes ligadas à sua atividade, como invasão de conta, empréstimo feito por terceiro e transações fora do perfil do cliente (Súmula 479 do STJ). Em golpes nos quais o próprio cliente fez a transferência, a responsabilidade depende do caso, por exemplo, se o banco deixou de bloquear operações atípicas. Comunique o banco imediatamente e peça a abertura do MED.",
        "secoes": [
            ("O que fazer nas primeiras horas", """
<ol>
<li>Ligue para o banco e peça o bloqueio da conta, dos cartões e a abertura do <strong>MED (Mecanismo Especial de Devolução)</strong> do Pix.</li>
<li>Registre boletim de ocorrência, que pode ser feito pela internet.</li>
<li>Faça prints das conversas, dos comprovantes e dos números ou perfis do golpista.</li>
<li>Formalize a contestação por escrito no banco e no Consumidor.gov.br.</li>
</ol>"""),
            ("Quando o banco costuma ser responsabilizado", """
<ul>
<li>conta invadida ou transações feitas sem participação do cliente;</li>
<li>empréstimo ou cartão contratado em nome do cliente por terceiro;</li>
<li>transferências em sequência, de valores altos e fora do padrão, sem bloqueio preventivo;</li>
<li>vazamento de dados que permitiu o golpe;</li>
<li>demora em bloquear a conta após o aviso do cliente.</li>
</ul>"""),
            ("Quando é mais difícil responsabilizar o banco", """
<p>Se o próprio cliente fez a transferência, sem falha de segurança do banco e dentro do seu perfil habitual, o Judiciário pode entender que houve culpa exclusiva da vítima ou de terceiro. Ainda assim, cada detalhe importa: o horário, os valores, os alertas do aplicativo e a reação do banco ao aviso.</p>"""),
        ],
        "base_legal": [
            "STJ, Súmula 479 (fortuito interno em fraudes bancárias)",
            "Código de Defesa do Consumidor, art. 14",
            "Regulamento do Pix do Banco Central (Mecanismo Especial de Devolução)",
        ],
        "faq": [
            ("O MED garante que vou receber o dinheiro de volta?", "Não. O MED permite bloquear e devolver valores que ainda estejam na conta do recebedor. Quanto mais rápido for o pedido, maiores as chances de recuperação."),
            ("Fizeram um empréstimo no meu nome. Preciso pagar as parcelas?", "Não se o contrato foi feito por terceiro sem a sua participação. Conteste por escrito, registre boletim de ocorrência e busque a declaração de inexistência da dívida, a devolução do que foi descontado e, conforme o caso, indenização."),
        ],
    },
    {
        "slug": "plano-de-saude-negou-cobertura",
        "categoria": "Saúde",
        "titulo": "Plano de saúde negou exame, cirurgia ou medicamento: o que fazer?",
        "title": "Plano de saúde negou cobertura: direitos do beneficiário e liminar",
        "descricao": "Quando a negativa do plano de saúde é abusiva, o rol da ANS após a Lei 14.454/2022, carência em urgência e como pedir liminar.",
        "resposta": "Peça a negativa por escrito, com o motivo e a cláusula do contrato. A operadora é obrigada a fornecê-la. A negativa pode ser abusiva quando há prescrição médica fundamentada, inclusive para tratamento fora do rol da ANS que atenda aos critérios da Lei 14.454/2022. Em urgência e emergência, a carência máxima é de 24 horas. Em casos graves, é possível pedir liminar na Justiça em poucos dias.",
        "secoes": [
            ("Negativas que costumam ser abusivas", """
<ul>
<li>tratamento prescrito pelo médico negado só por não constar no rol da ANS, quando presentes os requisitos legais;</li>
<li>recusa de atendimento de urgência ou emergência por carência após 24 horas da contratação (Súmula 597 do STJ);</li>
<li>limitação do tempo de internação (Súmula 302 do STJ);</li>
<li>cancelamento unilateral do contrato durante tratamento;</li>
<li>reajuste por faixa etária ou anual sem base contratual ou regulatória.</li>
</ul>"""),
            ("O rol da ANS depois da Lei 14.454/2022", """
<p>A Lei 14.454/2022 estabeleceu que o rol da ANS é a referência básica de cobertura, mas tratamentos fora dele devem ser cobertos quando houver comprovação de eficácia com base em evidências científicas, recomendação da Conitec ou de órgão de avaliação de tecnologias em saúde de renome internacional. O tema foi analisado pelo STF, que fixou critérios para essa cobertura. Por isso, o relatório médico detalhado é decisivo.</p>"""),
            ("Documentos para o pedido", """
<ul>
<li>negativa por escrito da operadora (é direito do beneficiário recebê-la);</li>
<li>relatório médico explicando a doença, o tratamento e a urgência;</li>
<li>exames e laudos;</li>
<li>contrato ou carteirinha do plano e comprovantes de pagamento.</li>
</ul>"""),
        ],
        "base_legal": [
            "Lei 9.656/1998 (planos de saúde), com alterações da Lei 14.454/2022",
            "STJ, Súmulas 302, 597 e 608",
            "Código de Defesa do Consumidor, arts. 47 e 51",
        ],
        "faq": [
            ("O Código de Defesa do Consumidor vale para plano de saúde?", "Sim, exceto para planos de autogestão, conforme a Súmula 608 do STJ."),
            ("Quanto tempo demora uma liminar?", "Em casos urgentes e bem documentados, o pedido de liminar costuma ser analisado em poucos dias, às vezes em horas. O tempo varia conforme o juízo."),
        ],
    },
    {
        "slug": "produto-com-defeito-troca-devolucao",
        "categoria": "Compras e serviços",
        "titulo": "Produto com defeito: a loja é obrigada a trocar?",
        "title": "Produto com defeito: prazos do CDC para troca, devolução e arrependimento",
        "descricao": "Prazos para reclamar de produto com defeito, os 30 dias para conserto, direito de arrependimento em compras online e o que fazer se a loja se recusar.",
        "resposta": "Pelo art. 18 do Código de Defesa do Consumidor, o fornecedor tem até 30 dias para consertar o produto com defeito. Se não resolver, o consumidor escolhe entre a troca, a devolução do valor pago corrigido ou o abatimento do preço. O prazo para reclamar é de 30 dias para produtos não duráveis e 90 dias para duráveis. Em compras online, há ainda 7 dias de arrependimento, sem precisar justificar.",
        "secoes": [
            ("Prazos para reclamar", """
<ul>
<li><strong>30 dias</strong> para produtos e serviços não duráveis, como alimentos e cosméticos.</li>
<li><strong>90 dias</strong> para produtos e serviços duráveis, como eletrônicos, móveis e veículos.</li>
<li>Para defeito oculto, o prazo começa quando o defeito aparece (art. 26, §3º, do CDC).</li>
<li>A garantia contratual do fabricante se soma à garantia legal.</li>
</ul>"""),
            ("Os 30 dias para conserto", """
<p>O fornecedor tem até 30 dias para sanar o vício. Se o problema não for resolvido, o consumidor pode exigir, à sua escolha, a substituição do produto, a restituição imediata da quantia paga ou o abatimento proporcional do preço. Em produtos essenciais, a troca pode ser exigida de imediato.</p>"""),
            ("Direito de arrependimento", """
<p>Em compras feitas fora da loja física, como pela internet, telefone ou aplicativo, o consumidor pode desistir em até <strong>7 dias</strong> a contar do recebimento, com devolução integral do valor, inclusive do frete (art. 49 do CDC).</p>"""),
            ("Loja e fabricante respondem juntos", """
<p>Loja, fabricante e marketplace respondem solidariamente pelo vício do produto. O consumidor pode cobrar de qualquer um deles.</p>"""),
        ],
        "base_legal": [
            "Código de Defesa do Consumidor, arts. 18, 26, 27 e 49",
        ],
        "faq": [
            ("A loja pode me mandar falar direto com o fabricante?", "Pode indicar a assistência técnica, mas continua responsável. Se o problema não for resolvido em 30 dias, a loja também pode ser cobrada."),
            ("Comprei e o produto nunca chegou. O que fazer?", "Peça o cumprimento da entrega ou o cancelamento com devolução integral (art. 35 do CDC). Guarde prints do pedido e das conversas e registre reclamação. Persistindo o problema, cabe ação judicial."),
        ],
    },
]
