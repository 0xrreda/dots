return {
	{
		-- Native treesitter highlighting & folding (no plugin needed for Neovim 0.12+)
		-- Parser installer to replace nvim-treesitter
		"romus204/tree-sitter-manager.nvim",
		config = function()
			-- With git older than 2.49 (Ubuntu 22.04, Debian 12) the plugin
			-- forgets to say which repository to use, so every build fails.
			local version = vim.version.parse(vim.fn.system("git --version"))
			if version and vim.version.lt(version, { 2, 49, 0 }) then
				local util = require("tree-sitter-manager.util")
				local concat = util.concat
				util.concat = function(...)
					local args = concat(...)
					local tmpdir = args[3] and args[3]:match("^%-%-work%-tree=(.+)")
					if tmpdir and args[4] == "clone" then
						table.remove(args, 2) -- "--no-advice" needs git 2.45
					elseif tmpdir then
						args[2] = "--git-dir=" .. tmpdir .. "/.git"
					end
					return args
				end
			end

			-- "all" also works, but builds over 350 parsers on every new PC
			local languages = {
				"bash", "c", "cmake", "cpp", "css", "csv", "diff", "dockerfile", "git_config",
				"gitcommit", "gitignore", "go", "haskell", "html", "java", "javascript", "json",
				"kotlin", "lua", "make", "markdown", "markdown_inline", "php", "python",
				"query", "regex", "rust", "scss", "sql", "toml", "tsx", "typescript", "vim",
				"vimdoc", "vue", "yaml",
			}
			local compiler = vim.iter({ "cc", "gcc", "clang" }):any(function(cc)
				return vim.fn.executable(cc) == 1
			end)
			require("tree-sitter-manager").setup({
				ensure_installed = compiler and languages or {},
			})

			-- Enable highlighting for all filetypes natively
			vim.api.nvim_create_autocmd("FileType", {
				pattern = "*",
				callback = function()
					pcall(vim.treesitter.start)
				end,
			})
		end,
	},
	{
		"kevinhwang91/nvim-ufo",
		dependencies = { "kevinhwang91/promise-async" },
		config = function()
			vim.o.foldlevel = 99
			vim.o.foldlevelstart = 99
			vim.o.foldenable = true
			vim.keymap.set("n", "zR", require("ufo").openAllFolds)
			vim.keymap.set("n", "zM", require("ufo").closeAllFolds)
			require("ufo").setup({})
		end,
	},
}
