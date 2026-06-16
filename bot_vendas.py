"""
🚀 BOT DE VENDAS — CARLOS BARRETO
===================================
Como usar:
1. Rode: py bot_vendas.py
"""

import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes, ConversationHandler

TOKEN = "8499170206:AAG89ZSiJiIBsuAHCuyZIA5OMH_UwtvSE88"

VENDEDOR = {
    "nome": "Carlos Barreto",
    "whatsapp": "5581999999999",
    "pix_copia_cola": "00020101021126480014br.gov.bcb.pix0126carlosbarreto964@gmail.com5204000053039865802BR5914CARLOS BARRETO6008PAULISTA62070503***6304D57D",
    "pix_email": "carlosbarreto964@gmail.com",
}

PLANOS = {
    "atendimento": {
        "emoji": "🛎️",
        "nome": "Bot de Atendimento ao Cliente",
        "preco": "R$ 97,00",
        "descricao": (
            "✅ Menu interativo completo\n"
            "✅ Horários de funcionamento\n"
            "✅ Localização e contatos\n"
            "✅ Tabela de serviços e preços\n"
            "✅ Dúvidas frequentes\n"
            "✅ Redirecionamento para atendente\n"
            "✅ Personalizado com dados do seu negócio"
        ),
        "valor": 97,
    },
    "cobranca": {
        "emoji": "💰",
        "nome": "Bot de Cobranças e Pagamentos",
        "preco": "R$ 127,00",
        "descricao": (
            "✅ Envio automático da chave PIX\n"
            "✅ Consulta de débitos por CPF\n"
            "✅ Segunda via de boleto\n"
            "✅ Confirmação de pagamentos\n"
            "✅ Formas de pagamento aceitas\n"
            "✅ Redirecionamento para financeiro\n"
            "✅ Personalizado com dados do seu negócio"
        ),
        "valor": 127,
    },
    "delivery": {
        "emoji": "🍕",
        "nome": "Bot de Pedidos / Delivery",
        "preco": "R$ 147,00",
        "descricao": (
            "✅ Cardápio completo interativo\n"
            "✅ Carrinho de compras virtual\n"
            "✅ Cálculo automático do total\n"
            "✅ Coleta de endereço de entrega\n"
            "✅ Resumo e confirmação do pedido\n"
            "✅ Integração com PIX\n"
            "✅ Personalizado com seu cardápio e preços"
        ),
        "valor": 147,
    },
    "pacote": {
        "emoji": "🎯",
        "nome": "Pacote Completo — 3 Bots",
        "preco": "R$ 297,00",
        "descricao": (
            "✅ Bot de Atendimento ao Cliente\n"
            "✅ Bot de Cobranças e Pagamentos\n"
            "✅ Bot de Pedidos / Delivery\n"
            "✅ Todos personalizados para seu negócio\n"
            "✅ Suporte para configuração\n"
            "🔥 Economia de R$ 74,00!"
        ),
        "valor": 297,
    },
}

logging.basicConfig(level=logging.INFO)

AGUARDANDO_COMPROVANTE = 1

MENU_PRINCIPAL = ReplyKeyboardMarkup([
    [KeyboardButton("🤖 Ver planos"), KeyboardButton("🎯 Pacote completo")],
    [KeyboardButton("❓ Como funciona"), KeyboardButton("📞 Falar com Carlos")],
], resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    nome = update.effective_user.first_name
    await update.message.reply_text(
        f"👋 Olá, *{nome}*! Bem-vindo(a)!\n\n"
        f"Sou o bot de vendas de *{VENDEDOR['nome']}*.\n\n"
        f"🤖 Aqui você pode adquirir bots personalizados para o seu negócio no Telegram!\n\n"
        f"Bots prontos, configurados e entregues para você usar imediatamente. 🚀\n\n"
        f"O que deseja?",
        parse_mode="Markdown",
        reply_markup=MENU_PRINCIPAL
    )

async def ver_planos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🛎️ Atendimento — R$ 97", callback_data="plano_atendimento")],
        [InlineKeyboardButton("💰 Cobranças — R$ 127", callback_data="plano_cobranca")],
        [InlineKeyboardButton("🍕 Delivery — R$ 147", callback_data="plano_delivery")],
        [InlineKeyboardButton("🎯 Pacote Completo — R$ 297 🔥", callback_data="plano_pacote")],
    ])
    await update.message.reply_text(
        "🤖 *Nossos Planos:*\n\nEscolha o bot ideal para o seu negócio:",
        parse_mode="Markdown",
        reply_markup=keyboard
    )

async def pacote_completo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    plano = PLANOS["pacote"]
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Quero comprar!", callback_data="comprar_pacote")],
        [InlineKeyboardButton("🔙 Voltar", callback_data="voltar")],
    ])
    await update.message.reply_text(
        f"{plano['emoji']} *{plano['nome']}*\n\n"
        f"{plano['descricao']}\n\n"
        f"💰 *Valor: {plano['preco']}*",
        parse_mode="Markdown",
        reply_markup=keyboard
    )

async def como_funciona(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ *Como Funciona:*\n\n"
        "1️⃣ Escolha o bot que deseja\n"
        "2️⃣ Realize o pagamento via PIX\n"
        "3️⃣ Envie o comprovante aqui\n"
        "4️⃣ Informe os dados do seu negócio\n"
        "5️⃣ Receba seu bot personalizado em até *24h*\n\n"
        "📌 O bot é entregue pronto para uso!\n"
        "📌 Inclui suporte para configuração.",
        parse_mode="Markdown",
        reply_markup=MENU_PRINCIPAL
    )

async def falar_carlos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📞 *Falar com {VENDEDOR['nome']}:*\n\n"
        f"📱 WhatsApp: wa.me/{VENDEDOR['whatsapp']}\n"
        f"📧 Email: {VENDEDOR['pix_email']}\n\n"
        f"⏰ Atendimento: Segunda a Sexta, 8h às 18h",
        parse_mode="Markdown",
        reply_markup=MENU_PRINCIPAL
    )

async def callback_plano(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "voltar":
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🛎️ Atendimento — R$ 97", callback_data="plano_atendimento")],
            [InlineKeyboardButton("💰 Cobranças — R$ 127", callback_data="plano_cobranca")],
            [InlineKeyboardButton("🍕 Delivery — R$ 147", callback_data="plano_delivery")],
            [InlineKeyboardButton("🎯 Pacote Completo — R$ 297 🔥", callback_data="plano_pacote")],
        ])
        await query.message.reply_text(
            "🤖 *Nossos Planos:*\n\nEscolha o bot ideal para o seu negócio:",
            parse_mode="Markdown",
            reply_markup=keyboard
        )
        return

    chave = data.replace("plano_", "").replace("comprar_", "")
    plano = PLANOS.get(chave)
    if not plano:
        return

    if data.startswith("plano_"):
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Quero comprar!", callback_data=f"comprar_{chave}")],
            [InlineKeyboardButton("🔙 Ver outros planos", callback_data="voltar")],
        ])
        await query.message.reply_text(
            f"{plano['emoji']} *{plano['nome']}*\n\n"
            f"{plano['descricao']}\n\n"
            f"💰 *Valor: {plano['preco']}*",
            parse_mode="Markdown",
            reply_markup=keyboard
        )

    elif data.startswith("comprar_"):
        context.user_data["plano_escolhido"] = chave
        await query.message.reply_text(
            f"🎉 Ótima escolha! *{plano['nome']}* por *{plano['preco']}*\n\n"
            f"💳 *Pague via PIX:*\n\n"
            f"📧 Chave: `{VENDEDOR['pix_email']}`\n\n"
            f"*Ou use o PIX Copia e Cola:*\n"
            f"`{VENDEDOR['pix_copia_cola']}`\n\n"
            f"✅ Após pagar, envie o *comprovante* aqui!\n\n"
            f"⏰ Seu bot será entregue em até *24 horas*.",
            parse_mode="Markdown"
        )
        return AGUARDANDO_COMPROVANTE

async def receber_comprovante(update: Update, context: ContextTypes.DEFAULT_TYPE):
    plano_chave = context.user_data.get("plano_escolhido", "nao informado")
    plano = PLANOS.get(plano_chave, {})
    nome_plano = plano.get("nome", "nao informado")
    preco = plano.get("preco", "nao informado")

    await update.message.reply_text(
        "✅ *Comprovante recebido!*\n\n"
        f"Obrigado pelo pagamento! 🙏\n\n"
        f"📋 *Seu pedido:* {nome_plano}\n"
        f"💰 *Valor:* {preco}\n\n"
        f"Em breve *{VENDEDOR['nome']}* entrará em contato para personalizar seu bot.\n\n"
        f"📱 WhatsApp: wa.me/{VENDEDOR['whatsapp']}\n\n"
        f"⏰ Prazo de entrega: até *24 horas*. 🚀",
        parse_mode="Markdown",
        reply_markup=MENU_PRINCIPAL
    )
    return ConversationHandler.END

async def mensagem_generica(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Use o menu abaixo ou digite /start para recomeçar! 😊",
        reply_markup=MENU_PRINCIPAL
    )

def main():
    app = Application.builder().token(TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CallbackQueryHandler(callback_plano, pattern="^comprar_")],
        states={
            AGUARDANDO_COMPROVANTE: [
                MessageHandler(filters.PHOTO | filters.Document.ALL | filters.TEXT, receber_comprovante)
            ]
        },
        fallbacks=[CommandHandler("start", start)]
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv)
    app.add_handler(CallbackQueryHandler(callback_plano))
    app.add_handler(MessageHandler(filters.Regex("^🤖 Ver planos$"), ver_planos))
    app.add_handler(MessageHandler(filters.Regex("^🎯 Pacote completo$"), pacote_completo))
    app.add_handler(MessageHandler(filters.Regex("^❓ Como funciona$"), como_funciona))
    app.add_handler(MessageHandler(filters.Regex("^📞 Falar com Carlos$"), falar_carlos))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mensagem_generica))

    print("🚀 Bot de Vendas de Carlos Barreto rodando...")
    app.run_polling()

if __name__ == "__main__":
    main()
