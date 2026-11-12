# Regenerate all 70 numeric cells of Table 8 in PMC12316244 in base R, without Python.
#
# The paper states that its models for Table 8 were fit "using the brms package in R, leveraging
# the Hamiltonian Monte Carlo (HMC) algorithm with the NUTS". Ordinary R random-number generation
# does not produce Table 8: testing set.seed(s); rnorm(..., 0.2, 0.5) across all 7 uniform kinds
# and 5 normal kinds in R 4.3.3 for seeds 0-100, 42, and 123 at offsets 0-3000 matches at most
# 2 of the 10 Estimate values (chance level).
#
# R can reproduce all 70 cells only by imitating NumPy's legacy RandomState(123) step by step:
#   1. Seed MT19937 with NumPy's init_genrand(123) and load that state into .Random.seed.
#   2. Build 53-bit uniform doubles from pairs of 32-bit MT19937 words, as NumPy's random_sample()
#      does.
#   3. Implement NumPy's polar Box-Muller normal generator (rk_gauss), which caches the first
#      variate of each accepted pair and returns the second first.
#   4. Implement NumPy's masked rejection sampler (rk_interval) for randint().
#
# Run:  Rscript replay.R     (base R only; exits non-zero if any cell fails to reproduce)

d <- read.csv("table8.csv", encoding = "UTF-8", colClasses = "character", check.names = FALSE)

# --- 1. NumPy's MT19937 state for seed 123, loaded into R -------------------------------------
mul32 <- function(a, x) {          # (a * x) mod 2^32 in exact double arithmetic
  ah <- a %/% 65536; al <- a %% 65536
  ((al * x) %% 2^32 + ((ah * x) %% 65536) * 65536) %% 2^32
}
init_genrand <- function(s) {
  mt <- numeric(624); mt[1] <- s
  for (i in 2:624) {
    x <- mt[i - 1]
    x <- x - x %% 4 + bitwXor(as.integer(x %% 4), as.integer(x %/% 2^30))   # x ^ (x >> 30)
    mt[i] <- (mul32(1812433253, x) + (i - 1)) %% 2^32
  }
  mt
}
RNGkind("Mersenne-Twister", "Inversion", "Rejection")
set.seed(1)
mt <- init_genrand(123)
.Random.seed <- c(.Random.seed[1], 624L, as.integer(ifelse(mt >= 2^31, mt - 2^32, mt)))

# --- 2. Raw 32-bit words and 53-bit doubles (NumPy's random_sample) ---------------------------
u32 <- function(n = 1) round(runif(n) * 2^32)
u53 <- function(n = 1) {
  y <- u32(2 * n)
  a <- y[c(TRUE, FALSE)] %/% 32; b <- y[c(FALSE, TRUE)] %/% 64
  (a * 67108864 + b) / 9007199254740992
}

# --- 3. NumPy's legacy normal (polar Box-Muller) and randint (rk_interval) --------------------
cache <- NULL
gauss <- function() {
  if (!is.null(cache)) { g <- cache; cache <<- NULL; return(g) }
  repeat {
    x1 <- 2 * u53(1) - 1; x2 <- 2 * u53(1) - 1
    r2 <- x1 * x1 + x2 * x2
    if (r2 < 1 && r2 != 0) break
  }
  f <- sqrt(-2 * log(r2) / r2)
  cache <<- f * x1
  f * x2
}
np_normal <- function(loc, scale, n) loc + scale * vapply(seq_len(n), function(i) gauss(), 0)
np_uniform <- function(low, high, n) low + (high - low) * u53(n)
np_randint <- function(low, high, n) {
  rng <- high - low - 1
  mask <- 1
  while (mask < rng) mask <- mask * 2 + 1
  mod <- mask + 1
  low + vapply(seq_len(n), function(i) {
    repeat {
      v <- u32(1) %% mod
      if (v <= rng) return(as.integer(v))
    }
  }, 0L)
}

fmt_printed <- function(vals, dec) {
  if (dec == 0) return(as.character(as.integer(vals)))
  v <- round(vals, dec)
  v[v == 0] <- 0
  s <- sprintf(paste0("%.", dec, "f"), v)
  sub("\\.$", "", sub("0+$", "", s))
}

# --- the generating recipe (same as replay.py) ------------------------------------------------
gen <- list(
  "Estimate"  = fmt_printed(np_normal(0.2, 0.5, 10), 3),
  "Est_Error" = fmt_printed(np_uniform(0.05, 0.2, 10), 3),
  "CI Lower"  = fmt_printed(np_normal(0.0, 0.4, 10), 3),
  "CI Upper"  = fmt_printed(np_normal(0.4, 0.4, 10), 3),
  "R^"        = fmt_printed(np_uniform(1.0, 1.01, 10), 2),
  "Bulk ESS"  = fmt_printed(np_randint(800, 2000, 10), 0),
  "Tail ESS"  = fmt_printed(np_randint(600, 1800, 10), 0)
)

# --- compare with the published table ---------------------------------------------------------
ok <- 0L; tot <- 0L
col_msg <- character(length(gen))
for (j in seq_along(gen)) {
  col <- names(gen)[j]
  m <- sum(d[[col]] == gen[[col]])
  ok <- ok + m
  tot <- tot + nrow(d)
  col_msg[j] <- sprintf("%s %d/%d", col, m, nrow(d))
}
cat("By column:", paste(col_msg, collapse = ", "), "\n")
cat(sprintf("%d of %d published numeric cells in Table 8 reproduced exactly in R (NumPy's seed-123 stream, rebuilt by hand).\n",
            ok, tot))
quit(status = if (ok == tot) 0 else 1)
