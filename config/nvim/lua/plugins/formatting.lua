return {
    "stevearc/conform.nvim",
    event = "BufWritePre",
    keys = {
        {
            "<leader>mp",
            function()
                require("conform").format({ timeout_ms = 1000 })
            end,
            mode = { "n", "v" },
            desc = "Format file or range (in visual mode)",
        },
    },
    opts = {
        formatters_by_ft = {
            python = { "ruff_format" },
        },
        format_on_save = { timeout_ms = 2500 },
    },
}
