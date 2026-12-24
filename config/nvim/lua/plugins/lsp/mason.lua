return {
	"williamboman/mason.nvim",
	dependencies = {
		"williamboman/mason-lspconfig.nvim",
		"WhoIsSethDaniel/mason-tool-installer.nvim",
	},
	config = function()
		-- import mason
		local mason = require("mason")

		-- import mason-lspconfig
		local mason_lspconfig = require("mason-lspconfig")

		local mason_tool_installer = require("mason-tool-installer")

		-- enable mason and configure icons
		mason.setup({
			ui = {
				icons = {
					package_installed = "✓",
					package_pending = "➜",
					package_uninstalled = "✗",
				},
			},
		})

		mason_lspconfig.setup({
			-- stylua is installed as a formatter (see conform), not as a language
			-- server, so keep mason-lspconfig from auto-enabling it
			automatic_enable = {
				exclude = { "stylua" },
			},
		})

		local tools = { "lua-language-server" }
		if vim.fn.executable("unzip") == 1 then
			vim.list_extend(tools, { "clangd", "stylua" })
		end
		-- `./install.sh --small` leaves these out: they need Node and much space
		if not vim.uv.fs_stat(vim.fn.expand("~/.local/state/dots/small")) then
			vim.list_extend(tools, {
				"html-lsp",
				"css-lsp",
				"emmet-ls",
				"typescript-language-server",
				"tailwindcss-language-server",
				"vue-language-server",
				"prettier",
				"eslint_d",
			})
		end
		mason_tool_installer.setup({ ensure_installed = tools })
	end,
}
