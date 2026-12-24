-- tokyonight is only the highlight engine here. The colors come from the
-- `theme` command, and nvim follows it live.
local state = vim.fn.expand("~/.local/state/dots")

local function apply()
	local ok, palette = pcall(dofile, state .. "/current/nvim.lua")
	if not ok then
		vim.cmd.colorscheme("habamax")
		return
	end
	local extra = palette.extra
	require("tokyonight.colors").styles.dots = palette
	require("tokyonight").setup({
		style = "dots",
		transparent = true,
		styles = {
			sidebars = "transparent",
			floats = "transparent",
			keywords = { italic = true, bold = true },
		},
		on_colors = function(c)
			c.border_highlight = extra.accent_dim
			c.terminal.blue = extra.accent_dim
			c.terminal.blue_bright = extra.accent
			c.terminal.cyan = extra.cyan_dim
			c.terminal.cyan_bright = extra.cyan
		end,
		on_highlights = function(hl)
			hl.CursorLineNr = { fg = extra.accent2, bold = true }
			hl.OilFloatBorder = { fg = extra.accent, bg = "NONE" }
			hl.OilFloatTitle = { fg = extra.accent2, bg = "NONE", bold = true }
			hl.IblIndent = { fg = extra.surface, nocombine = true }
			hl.IblScope = { fg = extra.accent_dim, nocombine = true }
		end,
	})
	vim.cmd.colorscheme("tokyonight")
end

local function watch()
	local watcher = vim.uv.new_fs_event()
	if watcher and vim.uv.fs_stat(state) then
		watcher:start(state, {}, function(_, name)
			if name == "current" then
				vim.schedule(apply)
			end
		end)
	end
end

return {
	{
		"folke/tokyonight.nvim",
		name = "tokyonight",
		lazy = false,
		priority = 1000,
		config = function()
			apply()
			watch()
		end,
	},
}
