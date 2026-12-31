---
title: Ngăn kéo những lý do cũ
form: 2
quote: "Thứ gì cũng có trong ngăn kéo. Khổ là ở chỗ ấy."
by: "Oliver, nói vọng lại từ đầu bên kia"
---

Oliver chỉ định ngó xem trong ngăn kéo dưới ô cửa nhỏ có gì. Cậu nắm tay cầm bằng đồng mà kéo, ngăn kéo trượt ra, rồi cứ thế trượt ra mãi. Cậu đi giật lùi qua cái lò nguội, qua cửa xưởng, sang tận bên kia sân. Khi Alice không còn thấy cậu đâu nữa vì cậu đã khuất sau cái máy bơm nước, ngăn kéo vẫn chưa hết, còn con mèo thì đã nhảy vào ngồi để đi nhờ.

Trong ngăn kéo toàn là thẻ. Mỗi tấm thẻ ghi một khẳng định mà đã có người đúc thành đồng và người thư ký đã nhận. Ngăn kéo này cũng có tên: người ta gọi là Mathlib, thư viện toán học của Lean. Thời nay trong đó có mấy trăm nghìn tấm thẻ. Thẻ nào nói đúng điều ta cần thì ta được đặt thẻ ấy lên tấm đồng của mình, và lý do ấy khỏi phải đúc lại lần thứ hai.

Hai bạn cần đúng một tấm. Bình phương chẵn thì số ấy chẵn, chỉ có vậy. Nhưng là tấm nào, và làm sao hỏi xin một thứ mà mình không biết tên?

![Hình 1. Ngăn kéo dưới ô cửa nhỏ. Một đầu ở trong xưởng, còn Oliver đã đi tìm đầu kia.](figs/01-vi.svg)

## Cái tên nói luôn nội dung

Người gác cổng rút ra một tấm thẻ và lấy ngón tay cái che phần chữ, chỉ để lộ cái tên: `le_of_dvd`. Trông như con mèo vừa đi ngang qua bàn phím. "Đọc đi," ông bảo.

Đọc được thật, vì mỗi mẩu là chữ viết tắt của một ký hiệu.

| Mẩu | Ký hiệu | Đọc là |
|---|---|---|
| `add`, `mul` | $+$ và $\cdot$ | cộng, nhân |
| `le`, `lt` | $\le$ và $<$ | nhỏ hơn hoặc bằng, nhỏ hơn |
| `dvd` | $\mid$ | là ước của |
| `pow` | $a^n$ | lũy thừa |
| `of` | | suy ra từ |

Cái tên nói kết luận trước, điều kiện sau. **Kết luận** là điều tấm thẻ khẳng định. Tiếp theo là chữ `of`, rồi mới tới các **điều kiện**, tức là những gì tấm thẻ đòi ta phải có. Vậy `le_of_dvd` nói: "nhỏ hơn hoặc bằng" suy ra từ "là ước của". Phần còn lại Alice đoán ra. Nếu $m$ là ước của $n$ thì $m\le n$, như $3$ là ước của $12$ và không lớn hơn $12$.

![Hình 2. Tên của một tấm thẻ, tháo rời từng mẩu. Đứng đầu là kết luận.](figs/02-vi.svg)

Có thể bạn thắc mắc sao không đặt tên thẻ theo tên người làm ra. Nhưng lúc đến bên ngăn kéo, ta đâu biết ai làm ra tấm thẻ mà hỏi tên. Ta chỉ biết đích của mình, và đi tìm tấm thẻ nào có kết luận khớp với đích ấy.

::: {.verse}
**Cách đặt tên thẻ**

| Đọc tên, biết thẻ nói gì:
|     Đứng đầu kết luận, còn thì theo sau.
| Giữa tên chữ OF nối nhau,
|     Nối đuôi điều kiện, nhiều câu để ngoài.
|
| Ngăn không thẻ khớp, kêu ai?
|     Tự ta ngồi chứng minh dài từng câu.
| Đặt tên theo lệ trước sau,
|     Cất vào, ai đến, cần đâu thì dùng.
:::

## Dòng chữ nhỏ

Người gác cổng nhấc ngón tay ra. Tấm thẻ nói nhiều hơn Alice đoán một chút. Thẻ nói về hai số tự nhiên $m$ và $n$, và đòi hai điều: $m$ là ước của $n$, và $n$ lớn hơn $0$. Điều thứ hai không có trong tên, và chuyện ấy cũng thường gặp.

Oliver đang trên đường quay lại dọc theo ngăn kéo, nói vọng vào rằng đòi thế là vẽ chuyện. Nhưng thử bỏ điều kiện thứ hai mà xem. Số $5$ là ước của $0$, vì $0=5\cdot0$. Thế mà $5$ không hề nhỏ hơn hoặc bằng $0$. Không có điều kiện ấy thì tấm thẻ khẳng định một điều sai, mà từ một tấm thẻ sai thì có thể đúc ra một khẳng định sai.

![Hình 3. Bốn thanh 3 ghép thành 12, và một thanh 3 không dài hơn 12. Không lấy thanh 5 nào thì được 0, nên 5 là ước của 0, nhưng 5 lại lớn hơn 0.](figs/03-vi.svg)

Biết tên thẻ nào thì gọi được thẻ ấy ra. Mệnh lệnh là `#check`, và người thư ký sẽ cho ta xem thẻ ghi gì. Nếu không có thẻ nào tên như vậy thì cũng được báo cho biết.

```lean
#check Nat.Prime.two_le
#check @Nat.le_of_dvd
#check @Nat.exists_infinite_primes
```

Chữ đứng trước dấu chấm đầu tiên cho biết thẻ nằm ở khu nào trong ngăn kéo, và `Nat` là khu của các số tự nhiên, kể từ số $0$. Thẻ thứ nhất nói rằng số nguyên tố nào cũng ít nhất là $2$. Thẻ thứ hai chính là tấm thẻ có dòng chữ nhỏ của chúng ta. (Dấu `@` là xin xem đủ mọi chữ cái trên thẻ, kể cả những chữ mà lúc dùng thẻ người thư ký tự điền lấy.) Thẻ thứ ba nói rằng với mọi $n$ đều có một số nguyên tố không nhỏ hơn $n$, vậy các số nguyên tố không bao giờ hết.

## Bốn cách tìm thẻ

Oliver về tới nơi, tóc đầy mạng nhện, và thử ngay cách thẳng thừng nhất. Cậu viết lên một mảnh giấy *làm ơn cho cái gì đó về bình phương* rồi đẩy qua khe. Người thư ký nói "Không". Như thế là phải. Có hàng nghìn tấm thẻ nhắc đến bình phương, và người thư ký không biết trong đầu ta đang nghĩ gì.

Có bốn cách dẫn tới một tấm thẻ, mỗi cách đòi ta một thứ khác nhau.

| Cách | Ta phải mang gì tới | Khi nào thì hỏng |
|---|---|---|
| Đoán tên, rồi `#check` | khẳng định bằng lời, đúng thứ tự | tên thật được ghép hơi khác |
| Hỏi người thư ký bằng `exact?` | đúng cái đích ấy, đặt trên tấm đồng | không thẻ nào khớp với đích y như đang viết |
| Dạo qua cuốn danh mục | chủ đề, và một giờ rảnh | ta không biết chủ đề ấy nằm ở đâu |
| Tìm theo dạng của khẳng định, hoặc bằng lời thường | khẳng định có chừa chỗ trống | ra nhiều thẻ quá, và phải tự đọc |

Cách thứ hai cần một chữ mới. Mệnh lệnh `exact`, theo sau là một tấm thẻ, nói rằng: đây đúng là thứ tôi còn nợ. Đặt dấu hỏi vào chỗ tấm thẻ thì người thư ký phải tự đi tìm. Người thư ký lục khắp ngăn kéo, tìm tấm thẻ nào có kết luận đúng là đích của ta, còn các điều kiện thì đã nằm sẵn trong khay ĐANG CÓ.

```lean
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := by exact?
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact?
```

Đọc thành lời, tấm thứ nhất nói: cho $p$ là một số tự nhiên, và $p$ là số nguyên tố (`p.Prime`, điều này được đặt tên là `hp`). Khi đó $2\le p$. Người thư ký đưa ra tấm thẻ `Nat.Prime.two_le`. Tấm thứ hai nói: nếu $a$ là ước của $b$ và $0<b$ thì $a\le b$. Lần này là tấm thẻ `Nat.le_of_dvd`. Alice để ý thấy trên tấm đồng này có đủ cả hai điều kiện, `h` và `hb`. Thiếu `hb` thì khẳng định sai khi $b=0$, và khi ấy chẳng có thẻ nào mà tìm.

Có khi phải chờ một phút hoặc lâu hơn, vì đúng là người thư ký đi hết cả ngăn kéo. Vả lại, đi như vậy chỉ để so khớp thôi. Đích của ta mà viết ngược lại, hoặc chỉ là một phần của điều ghi trên thẻ, thì có thể người thư ký đi ngang qua đúng tấm thẻ cần tìm mà không dừng.

![Hình 4. Từ một cái đích tới một tấm thẻ. Cách nào hỏng thì theo mũi tên đỏ sang cách kế tiếp. Nếu hỏng cả thì ta thử tự chứng minh.](figs/04-vi.svg)

## Tấm thẻ cho dòng 6

Alice thử cách thứ nhất. Đích của dòng 6 là: $2$ là ước của $a$. Điều ấy phải suy ra từ: $2$ là ước của $a^2$, mà đây là một lũy thừa. Cô xếp các mẩu thành hàng, kết luận đứng trước, và được `dvd_of_dvd_pow`. "Là ước, suy ra từ là ước của lũy thừa," cô đọc. Nhưng thẻ nằm ở khu nào? Trang chữ trên cổng nói về số $2$, mà $2$ là số nguyên tố, nên Oliver chạy tới khu `Nat.Prime`, và tấm thẻ nằm ở đó thật: `Nat.Prime.dvd_of_dvd_pow`.

*Nếu p là số nguyên tố, và p là ước của một lũy thừa của m, thì p là ước của m.*

Tấm thẻ cho nhiều hơn hẳn điều hai bạn xin. Hai bạn muốn biết một chuyện về số $2$ và về bình phương, còn tấm thẻ nói về mọi số nguyên tố và mọi lũy thừa. Chẳng sao cả. Khẳng định về tất cả thì dùng được cho từng trường hợp: đặt $2$ vào chỗ của $p$, đặt $a$ vào chỗ của $m$, và lấy lũy thừa bậc hai.

| Tấm thẻ đòi | Ta đặt vào | Lấy ở đâu ra |
|---|---|---|
| một số nguyên tố $p$ | $2$ | có một tấm thẻ riêng nói $2$ là số nguyên tố |
| $p$ là ước của $m^n$ | $2$ là ước của $a^2$ | dòng 5 trên cổng |
| thì $p$ là ước của $m$ | $2$ là ước của $a$ | đây chính là dòng 6 |

![Hình 5. Tấm thẻ đã điền đủ các chỗ. Điều kiện đi vào từ dưới, dòng 6 đi ra phía trên.](figs/05-vi.svg)

Oliver đọc lại tấm thẻ và dừng ở chữ *nguyên tố*. Hôm trước, lúc còn đứng trên thang, hai bạn đã đặt số $4$ vào chỗ số $2$, và trang chữ gãy đúng ở bậc này. Bây giờ thì rõ vì sao. Số $4$ là ước của $2^2$ mà không là ước của $2$, và $4$ không phải số nguyên tố. Trang chữ trên cổng không hề cho biết mình đã dùng tính chất ấy của số $2$. Tấm thẻ thì nói ra.

Nhưng số nguyên tố thì có liên quan gì ở đây? Hai chiếc bình trong Chương 8 giúp được ta. Lấy $p=3$ và $a=5$. Số nguyên tố $3$ chỉ có hai ước là $1$ và $3$, mà $3$ không là ước của $5$. Vậy $3$ và $5$ chỉ có ước chung là $1$, và hai chiếc bình như thế đong được đúng $1$ lít: $2\cdot3-5=1$. Bây giờ lấy mọi thứ gấp năm lần.

$$2\cdot3\cdot5-5\cdot5=5$$

Giả sử $3$ là ước của $5\cdot5$. Khi đó cả hai phần ở vế trái đều chia hết cho $3$, nên số $5$ ở vế phải cũng chia hết cho $3$. Điều này sai. Vậy $3$ cũng không là ước của $5\cdot5$. Với số nguyên tố $p$ nào và số $a$ nào không chia hết cho $p$ cũng nói được như thế, vì hai số ấy bao giờ cũng đong được $1$. Đó là điều ta tạm tin theo Chương 8. Với lũy thừa tiếp theo thì lấy mọi thứ gấp $25$ lần: $2\cdot3\cdot25-5\cdot25=25$. Nếu $3$ là ước của $5\cdot25$, tức là $5^3$, thì $3$ cũng là ước của $25$, mà ta vừa thấy là không phải. Cứ thế đi từ lũy thừa này sang lũy thừa sau. Còn với $4$ và $2$ thì hỏng ngay từ đầu. Hai chiếc bình này chỉ đong được $2$, $4$, $6$ và những số chẵn khác, chẳng bao giờ đong được $1$.

![Hình 6. Bình 3 và bình 5 đong được 1. Bình 4 và bình 2 chỉ đong được những lượng chẵn.](figs/06-vi.svg)

Thế là tấm thẻ mở được nhiều hơn một dòng. Cả trang chữ giờ dùng được cho số $3$, cho số $5$ và số $7$: không phân số nào có bình phương bằng một trong những số ấy.

## Khi không có tấm thẻ nào

Không ai hứa rằng lý do nào cũng có sẵn trong ngăn kéo. Có khi điều ta cần là điều mới, có khi chưa ai cần tới, có khi thẻ có đó nhưng viết ở một dạng không khớp. Lúc ấy ta làm như Alice đã làm trong nhà gác với những số lẻ và chữ $k$. Ta chứng minh điều ấy thành một bổ đề riêng, đặt tên theo lệ, và từ đó về sau cứ thế mà dùng.

Oliver giờ đã hiểu vì sao ngăn kéo dài đến vậy. Ở đầu bên kia, sau cái máy bơm nước, cậu thấy một cây bút chì buộc dây và một chồng thẻ còn trắng.

## Con đường đã đi

![Hình 7. Món nợ đã trả. Dòng 6 và dòng 9 tựa vào tấm thẻ và vào điều "2 là số nguyên tố". Một then cửa đã mở.](figs/07-vi.svg)

Hai bạn đặt tấm thẻ lên tấm đồng, vào chỗ trước đây là chữ `sorry`, một lần cho $a$ và một lần cho $b$, rồi đẩy tấm đồng qua khe. Ống tay áo xám làm việc rất thong thả. Rồi giọng nói cất lên: "Có". Lần này không có thẻ đỏ nào đi kèm.

Trong cánh cổng, một vật nặng trượt lui. Hai bạn chạy băng qua sân, Oliver lấy cả hai tay mà đẩy, nhưng cổng vẫn đóng. Còn một then cửa thứ hai. Người gác cổng ôn tồn hỏi: người thư ký vừa nói "Có", nhưng chính xác là "Có" với điều gì? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Tên của một bổ đề.** Trước tiên là kết luận, rồi tới `of`, rồi tới các điều kiện. `le_of_dvd` nói: $m\le n$ suy ra từ $m\mid n$, nếu $0<n$.
>
> **Bốn cách tìm.** Đoán tên rồi thử bằng `#check`. Hỏi bằng `exact?`. Đọc tài liệu. Tìm theo dạng của khẳng định hoặc bằng lời thường.
>
> **Nếu không có:** chứng minh thành một bổ đề riêng, rồi gọi tên ra mà dùng.
>
> **Bổ đề cho cánh cổng.** Cho $p$ là số nguyên tố, $m$ và $n$ là số tự nhiên.
>
> $$p\mid m^n\ \Rightarrow\ p\mid m$$
>
> Với $p=2$ và $n=2$, đây là dòng 6. Nếu $p$ không phải số nguyên tố thì có thể sai: $4\mid2^2$, nhưng $4\nmid2$.

Cách đọc các ký hiệu: $p\mid m$ đọc là "$p$ là ước của $m$", còn $4\nmid2$ đọc là "$4$ không là ước của $2$". Mũi tên $\Rightarrow$ đọc là "nếu vế trái đúng thì vế phải đúng". Vậy bổ đề nói: nếu số nguyên tố $p$ là ước của một lũy thừa của $m$ thì $p$ là ước của $m$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tên ghép từ khẳng định | Ngón tay cái che phần chữ của tấm thẻ | Đoán ra một cái tên chưa ai nói cho mình |
| Điều kiện | $5$ là ước của $0$ mà lại lớn hơn $0$ | Biết thẻ đòi gì trước khi dùng thẻ |
| `exact?` | Dấu hỏi đặt vào chỗ của tấm thẻ | Nhờ người thư ký tìm thẻ vừa khít |
| Bổ đề rộng hơn điều mình cần | Mọi số nguyên tố, mọi lũy thừa | Đặt số của mình vào |
| Không có thẻ | Chồng thẻ trắng ở đầu bên kia | Chứng minh một lần, dùng nhiều lần |

## Thử nghĩ xem

1. Theo bạn, hai tấm thẻ `add_comm` và `mul_pos` nói gì? Mẩu `comm` nghĩa là hai thứ đổi chỗ được cho nhau, còn `pos` nghĩa là "lớn hơn $0$".
2. Số $6$ không phải số nguyên tố. Tấm thẻ cho dòng 6 nói gì về câu "nếu $6$ là ước của $m^2$ thì $6$ là ước của $m$"? Hãy thử $m=2$, $m=6$ và $m=9$.
3. Người thư ký không tìm được thẻ nào cho đích của bạn. Hãy kể ba việc bạn có thể làm tiếp.

::: {.answers}
**Lời giải.** 1. `add_comm` nói $a+b=b+a$. `mul_pos` nói rằng tích của hai số lớn hơn $0$ thì lớn hơn $0$. 2. Tấm thẻ không nói gì về số $6$, không bảo câu ấy đúng, cũng không bảo câu ấy sai. Các bình phương là $4$, $36$ và $81$. Chỉ có $36$ chia hết cho $6$, và $6$ là ước của $6$, nên ba lần thử không bác bỏ được câu ấy. Thật ra câu ấy đúng: nếu $6$ là ước của $m^2$ thì hai số nguyên tố $2$ và $3$ cũng là ước của $m^2$, theo tấm thẻ thì cả hai là ước của $m$, và khi đó $6$ cũng vậy. 3. Chẳng hạn: viết đích ở một dạng khác, cắt đích thành hai đích nhỏ hơn, tìm theo dạng của khẳng định, hoặc tự chứng minh thành một bổ đề riêng.
:::

## Ghi chú lịch sử

**Tấm thẻ số 30.** Lý do cho dòng 6 nằm trong bộ *Cơ sở* của Euclid, Quyển VII, Mệnh đề 30. Mệnh đề ấy nói: nếu hai số nhân với nhau thành một số nào đó, và một số nguyên tố đo được tích ấy, thì số nguyên tố ấy cũng đo được một trong hai số ban đầu. Chữ "đo được" ở đây nghĩa là "là ước của". Dòng 6 là trường hợp hai số bằng nhau và số nguyên tố là $2$. Euclid giả sử số nguyên tố không đo được số thứ nhất, rồi chứng tỏ rằng khi đó số nguyên tố ấy đo được số thứ hai. Để làm việc này ông dùng bốn mệnh đề có trước trong cùng quyển.

*Nguồn: Euclid, Elements, Quyển VII, Mệnh đề 30, bản tiếng Anh kèm bình luận của D. E. Joyce, Clark University.*

**Ngăn kéo dài bao nhiêu?** Thư viện tự đếm lấy mình. Ngày 31 tháng 12 năm 2026, trang thống kê của thư viện ghi 301 936 định lý, 147 274 định nghĩa và 772 người đóng góp. Thư viện còn có một trang quy tắc đặt tên, trong đó có một bảng nhỏ đổi ký hiệu thành chữ. Với mũi tên "nếu ... thì ...", bảng ấy ghi chữ "of", kèm lời dặn rằng kết luận được nêu trước, còn giả thiết thì thường được lược đi. Vì vậy tấm thẻ có $m\le n$ không nhắc trong tên rằng $n$ phải lớn hơn $0$.

*Nguồn: cộng đồng Mathlib, "Mathlib statistics" và "Mathlib naming conventions", mathlib.org, đọc ngày 31 tháng 12 năm 2026.*
