return {
	"stevearc/conform.nvim",
	event = { "BufReadPre", "BufNewFile" },
	config = function()
		local conform = require("conform")

		conform.setup({
			formatters_by_ft = {
				javascript = { "prettier" },
				typescript = { "prettier" },
				javascriptreact = { "prettier" },
				typescriptreact = { "prettier" },
				vue = { "prettier" },
				css = { "prettier" },
				html = { "prettier" },
				json = { "prettier" },
				yaml = { "prettier" },
				lua = { "stylua" },
				py = { "ruff" },
				c = { "c_formatter_42" },
			},
			formatters = {
				c_formatter_42 = { command = "c_formatter_42", stdin = true },
			},
			format_on_save = function(buf)
				-- clangd must not reformat C files: that breaks the norm
				local is_c = vim.bo[buf].filetype == "c"
				return { lsp_format = is_c and "never" or "fallback", timeout_ms = 2500 }
			end,
		})

		vim.keymap.set({ "n", "v" }, "<leader>mp", function()
			conform.format({
				lsp_format = vim.bo.filetype == "c" and "never" or "fallback",
				async = false,
				timeout_ms = 1000,
			})
		end, { desc = "Format file or range (in visual mode)" })
	end,
}
