-- 42 header: F1 or :Stdheader. If your 42 login is not your Linux username, put
-- `export LOGIN_42=...` in ~/.zshrc.local.
return {
	"Diogo-ss/42-header.nvim",
	cmd = { "Stdheader" },
	keys = { "<F1>" },
	opts = {
		default_map = true,
		auto_update = true,
	},
	config = function(_, opts)
		-- the plugin prefers $USER and $MAIL over its options, but not over these
		vim.g.user = vim.env.LOGIN_42 or vim.env.USER
		vim.g.mail = vim.g.user .. "@student.1337.ma"
		require("42header").setup(opts)
	end,
}
