return {
    {
        "nvim-treesitter/nvim-treesitter",
        branch = "main",
        lazy = false,
        build = ":TSUpdate",
        config = function()
            local ts = require("nvim-treesitter")
            local available = ts.get_available()
            -- Building a language needs a C compiler
            local can_build = vim.iter({ "cc", "gcc", "clang" }):any(function(cc)
                return vim.fn.executable(cc) == 1
            end)

            local function enable(buf, lang)
                if not vim.api.nvim_buf_is_valid(buf) or not pcall(vim.treesitter.start, buf, lang) then
                    return
                end
                if vim.treesitter.query.get(lang, "indents") then
                    vim.bo[buf].indentexpr = "v:lua.require'nvim-treesitter'.indentexpr()"
                end
            end

            -- A language is installed the first time you open a file of it
            vim.api.nvim_create_autocmd("FileType", {
                callback = function(args)
                    local lang = vim.treesitter.language.get_lang(args.match)
                    if not lang then
                        return
                    end
                    if vim.list_contains(ts.get_installed("parsers"), lang) or not can_build then
                        enable(args.buf, lang)
                    elseif vim.list_contains(available, lang) then
                        ts.install(lang):await(function()
                            vim.schedule(function()
                                enable(args.buf, lang)
                            end)
                        end)
                    end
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
