return {
    "stevearc/oil.nvim",
    dependencies = { { "echasnovski/mini.icons", opts = {} } },
    config = function()
        require("oil").setup({
            default_file_explorer = true,
            view_options = {
                show_hidden = true,
                is_always_hidden = function(name)
                    return name == ".git"
                end,
            },
            float = {
                padding = 2,
                max_width = 0.5,
                border = "rounded",
                win_options = {
                    winhighlight = "FloatBorder:OilFloatBorder,FloatTitle:OilFloatTitle",
                },
            },
        })

        vim.keymap.set("n", "ef", ":lua require('oil').toggle_float()<CR>", { desc = "Browse files" })
    end,
}
