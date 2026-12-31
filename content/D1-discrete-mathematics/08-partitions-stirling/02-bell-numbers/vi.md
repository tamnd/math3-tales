---
title: Bài hát bốn câu
form: 2
quote: "Bốn mươi năm nay tôi chở đúng một điệu hát. Còn lời thì lên xuống dọc đường, muốn bến nào cũng được."
by: "Mái chèo bên trái của bến thuyền"
---

Bến thuyền có một bài hát một điệu, bốn câu, và bà lái đò cứ theo nhịp ấy mà chèo. Hát hết một khổ, bà mới khua chèo một lần. Hôm ấy gió thổi ngược, hành khách chỉ thuộc có một khổ và đã hát nó mười một lần. Bác thợ bánh bảo thà bác bơi còn hơn. Thế là cô đưa thư đề nghị cả thuyền đặt lời mới, và mỗi khổ mới phải gieo vần theo một kiểu chưa khổ nào dùng.

Oliver tính xem như thế thì hát được bao lâu. Bốn câu có sáu cặp câu, mỗi cặp hoặc vần với nhau hoặc không. Vậy có $2^6=64$ phương án, đủ hát cả mùa hè. Bác thợ bánh nhắm mắt chọn cho ba cặp đầu tiên. Câu $1$ vần với câu $2$: có. Câu $2$ vần với câu $3$: có. Câu $1$ vần với câu $3$: không. Mọi người cất tiếng hát, và không ai hát cho xong được. Khổ hát không có chỗ dừng, đôi mái chèo giơ mãi giữa không trung, còn con thuyền thì từ từ xoay tròn giữa cảng.

Trong $64$ phương án của Oliver, có bao nhiêu phương án hát được?

## Vần được chuyền tay

Ở đây, hai câu vần với nhau nghĩa là chữ cuối của chúng có cùng một vần, như "thôi" với "ngồi". Ta chỉ kể vần ở cuối câu, không kể vần lưng như trong thơ lục bát. Hiểu thế rồi thì dễ thấy cái khó nằm ở đâu. "Thôi" cùng vần với "ngồi", "ngồi" cùng vần với "đôi", vậy "thôi" cùng vần với "đôi". Câu thứ hai nhận vần của câu thứ nhất rồi chuyền cho câu thứ ba. Chọn xong cho hai cặp đầu, bác thợ bánh đã chọn luôn cho cặp thứ ba.

![Hình 1. Bên trái, một khổ có câu 1 vần với câu 3, câu 2 vần với câu 4. Bên phải, khổ của bác thợ bánh: đã có hai cặp vần thì không thể thiếu cặp thứ ba.](figs/01-vi.svg)

::: {.verse}
**Khổ hát không có đoạn kết**

| Câu đầu vần với câu hai,
| Hai đem vần ấy trao ngay câu kề.
| Câu ba, câu một: chớ hề!
| Cả thuyền hát mãi, chẳng về đến nơi.
| Hát nhanh, hát chậm, hụt hơi,
| Câu hai đã lỡ nhận lời câu trên.
| Vần trao câu kế tự nhiên,
| Câu ba nhận lấy, con thuyền xoay quanh.
:::

Chuyện gieo vần có ba quy tắc. Mỗi câu vần với chính nó. Nếu câu này vần với câu kia thì câu kia cũng vần với câu này. Và nếu câu thứ nhất vần với câu thứ hai, câu thứ hai vần với câu thứ ba, thì câu thứ nhất vần với câu thứ ba. Ba tính chất ấy lần lượt có tên là phản xạ, đối xứng và bắc cầu. Quan hệ nào có đủ cả ba gọi là **quan hệ tương đương**. "Bằng tuổi với" cũng là một quan hệ như vậy. "Đứng cạnh" thì không. Chẳng câu nào đứng cạnh chính nó, và câu $1$ đứng cạnh câu $2$, câu $2$ đứng cạnh câu $3$, nhưng câu $1$ không đứng cạnh câu $3$. Nếu hỏi "đứng cạnh" thay vì "vần với", bác thợ bánh chọn như thế hoàn toàn ổn.

Bây giờ ta có thể xem hết $64$ phương án, xếp theo số cặp câu vần với nhau.

| Số cặp vần | Phương án của Oliver | Hát được | Vì sao |
|---:|---:|---:|---|
| 0 | 1 | 1 | bốn vần khác nhau |
| 1 | 6 | 6 | cặp nào cũng được |
| 2 | 15 | 3 | hai cặp không được có câu chung: $12\mid34$, $13\mid24$, $14\mid23$ |
| 3 | 20 | 4 | ba câu cùng vần |
| 4 | 15 | 0 | bao giờ cũng kéo theo cặp thứ năm |
| 5 | 6 | 0 | bao giờ cũng kéo theo cặp thứ sáu |
| 6 | 1 | 1 | cả bốn câu cùng vần |

Cộng lại được $1+6+3+4+1=15$ khổ, còn $49$ phương án kia làm thuyền xoay tròn. Khi có bốn hoặc năm cặp vần, thế nào cũng có ba câu giống ba câu của bác thợ bánh, và thế nào cũng kéo theo cặp còn thiếu.

## Mười lăm khổ hát, mười lăm chuyến thuyền

Câu nào vần với câu nào? Nếu xếp các câu cùng vần vào một nhóm thì mỗi câu ở trong đúng một nhóm, và không nhóm nào rỗng. Đó là một phân hoạch, như ở câu chuyện 8.1, khi bốn người đi chung thuyền. Ở đó, số thuyền đã ghi trên vé. Ở đây không ai bảo khổ hát phải có mấy vần. Vậy ta cộng hàng của số bốn trong bảng ở 8.1: một vần có $1$ cách, hai vần có $7$ cách, ba vần có $6$ cách, bốn vần có $1$ cách, và $1+7+6+1=15$.

Để ghi lại các kiểu gieo vần, người ta dùng chữ cái. Câu đầu nhận chữ $a$. Mỗi câu sau nhận chữ của những câu cùng vần với nó, hoặc, nếu vần của nó là vần mới, nhận chữ cái tiếp theo chưa dùng. Vì thế ta không được tùy ý chọn thứ tự chữ cái, và không kiểu nào bị viết hai lần. Bài hát của bến thuyền, chỉ có câu $2$ vần với câu $4$, là $abcb$.

![Hình 2. Cả mười lăm kiểu gieo vần của khổ bốn câu, xếp theo số vần. Vòng cung nối mỗi câu với câu cùng vần kế tiếp. Ở *aaaa*, ba vòng cung là đủ thấy, tuy cả sáu cặp câu đều vần với nhau.](figs/02-vi.svg)

Số tất cả phân hoạch của một tập hợp có $n$ phần tử, với bao nhiêu khối cũng được, gọi là **số Bell** $B_n$, đọc là "B n". Số này đặt theo tên nhà toán học Eric Temple Bell. Trong tiếng Anh "bell" là cái chuông, nên cái tên cũng hợp với một bài hát, tuy chẳng liên quan gì đến chuông. Vậy $B_4=15$. Với một, hai và ba câu, ta được $B_1=1$, $B_2=2$ và $B_3=5$: $aaa$, $aab$, $aba$, $abb$, $abc$. Không có câu nào thì có một cách, là im lặng, nên $B_0=1$.

## Hỏi câu cuối cùng

Bác thợ đồng hồ muốn một khổ năm câu. Có phải vẽ lại tất cả các vòng cung không?

Alice hỏi câu cuối, như lần trước cô hỏi người khách cuối. Lần này cô hỏi: những câu nào **không** vần với bạn? Giả sử có $k$ câu như thế. Có $\binom4k$ cách chọn chúng từ bốn câu kia, và chương 3 có cả một bảng tam giác cho những số này. Những câu còn lại vần với câu cuối, nên phần chúng đã xong. $k$ câu được chọn thì còn phải tự chia nhau, và đó là một bài hát ngắn hơn, có $B_k$ kiểu.

| Số câu không vần với câu 5 | Số cách chọn | Số kiểu của riêng chúng | Tích |
|---:|---:|---:|---:|
| 0 | 1 | $B_0=1$ | 1 |
| 1 | 4 | $B_1=1$ | 4 |
| 2 | 6 | $B_2=2$ | 12 |
| 3 | 4 | $B_3=5$ | 20 |
| 4 | 1 | $B_4=15$ | 15 |

Tổng là $B_5=1+4+12+20+15=52$. Không sót khổ năm câu nào, vì khổ nào cũng có câu cuối. Cũng không khổ nào bị đếm hai lần, vì với mỗi khổ, Alice chỉ nhận được một lời đáp.

![Hình 3. Một trong 12 kiểu của hàng giữa: câu 2 và câu 4 không vần với câu 5, và hai câu ấy làm thành một bài hát ngắn riêng. Các câu 1, 3 và 5 đều vần với nhau.](figs/03-vi.svg)

Độ dài nào cũng hỏi được như thế. Với khổ hơn $n$ câu một câu, ta có

$$B_{n+1}=\binom n0B_0+\binom n1B_1+\dots+\binom nnB_n.$$

Nói thành lời: chọn những ai không đi với phần tử cuối, để họ tự chia nhóm, rồi cộng lại theo mọi cỡ.

## Một bảng tam giác tự cộng lấy

Công thức ấy dùng được, nhưng phải biết các số $\binom nk$. Có một bảng chỉ cần đến phép cộng. Hàng đầu là số $1$. Mỗi hàng mới bắt đầu bằng số cuối cùng của hàng trên. Mỗi số tiếp theo là tổng của số đứng bên trái nó và số nằm ngay trên số bên trái ấy.

| Số câu | Số thứ nhất | Thứ hai | Thứ ba | Thứ tư | Thứ năm |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | | | | |
| 2 | 1 | 2 | | | |
| 3 | 2 | 3 | 5 | | |
| 4 | 5 | 7 | 10 | 15 | |
| 5 | 15 | 20 | 27 | 37 | 52 |

![Hình 4. Hàng của bốn câu mọc ra từ hàng của ba câu.](figs/04-vi.svg)

Ở đầu bên phải là các số $1,2,5,15,52$. Có thể chỉ là tình cờ, nên ta phải hỏi các số ở giữa đếm cái gì. Hãy lấy hàng của bốn câu và nhìn vào câu cuối. Nếu nó không được vần với câu nào thì có $5$ kiểu, vì ba câu kia muốn sao cũng được. Nếu nó chỉ được phép vần với câu $1$ thì có $7$ kiểu: năm kiểu vừa rồi, $aaab$, $aabc$, $abac$, $abbc$, $abcd$, và hai kiểu mà nó có vần với câu $1$ thật, $abba$ và $abca$. Nếu được phép vần với câu $1$ và câu $2$ thì có $10$, còn nếu được phép vần với cả ba câu thì có $15$, tức là tất cả.

Vì sao từ $7$ lại thành $10$? Những kiểu mới thêm vào là những kiểu mà câu $4$ có vần với câu $2$. Có ba kiểu như thế. Hãy gạch câu $2$ trong mỗi kiểu, rồi đặt lại chữ cái từ đầu.

| Kiểu mới | $aaba$ | $abab$ | $abcb$ |
|---|---|---|---|
| Khi bỏ câu 2 | $aba$ | $aab$ | $abc$ |

Bỏ như vậy không mất gì, vì câu $2$ cùng vần với câu $4$, mà câu $4$ vẫn còn đó. Những gì còn lại là các kiểu của khổ ba câu, trong đó câu cuối chỉ được phép vần với câu $1$. Số kiểu ấy nằm ở hàng trên, và là $3$. Vậy $7+3=10$. Bước nào của hàng nào cũng có lý do ấy, nên bảng đúng ở mọi hàng.

## Mười lăm lần thử cho bốn cái tên

Những kiểu gieo vần này không chỉ để giải khuây lúc ngồi thuyền. Một chương trình máy tính nhận danh sách bốn cái tên rồi gửi thư cho từng người. Tên nào có mặt nhiều lần trong danh sách thì cũng chỉ được gửi một lá. Giả sử chương trình không nhìn gì khác, chỉ xem những tên nào trùng nhau. Phải thử bao nhiêu danh sách mới tin được nó? Tên thì nhiều vô kể, nhưng chỉ có $15$ kiểu trùng, nên thử $15$ lần là đủ.

Với danh sách dài hơn, lối này sớm bị chặn lại. Các số Bell đi tiếp là

$$203,\quad 877,\quad 4140,\quad 21\,147,\quad 115\,975$$

cho sáu đến mười thứ. Bài thơ sonnet có mười bốn câu, mà $B_{14}=190\,899\,322$. Nếu hát mỗi kiểu một bài, mỗi bài một phút, suốt ngày suốt đêm, thì phải mất hơn $360$ năm.

![Hình 5. Các số Bell từ một đến tám câu.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ con thuyền xoay tròn đến bảng tam giác.](figs/06-vi.svg)

Mười lăm khổ hát là đủ, và con thuyền ngược gió đã về đến bến.

::: {.verse}
**Hỏi câu cuối cùng**

| Câu cuối ơi, xin hỏi:
| Những ai chẳng cùng vần?
| Chọn ra rồi, mời họ
| Đứng riêng thành một phần.
|
| Họ hát bài ngắn hơn,
| Số xưa ta đã có.
| Chọn, nhân, rồi cộng lại,
| Số mới hiện ra đó.
:::

Lên bờ rồi, các vị khách vẫn còn ngân nga. Bác làm vườn nắm tay bác thợ may, bác thợ may nắm tay bác thợ bánh, và chẳng mấy chốc cả cầu tàu múa thành những vòng tròn. Alice định gọi đó là một phân hoạch rồi bỏ $B_n$ vào túi mà về nhà. Nhưng trong vòng múa, ai nắm tay ai lại là chuyện quan trọng. Vậy bây giờ có bao nhiêu điệu múa?

## Bí mật toán học

> **Số Bell.** $B_n$ là số tất cả phân hoạch của một tập hợp có $n$ phần tử. $B_0=1$, và với $n\ge1$
> $$B_n=S(n,1)+S(n,2)+\dots+S(n,n).$$
>
> **Hệ thức.** $B_{n+1}$ là tổng của $\binom nk\,B_k$ với $k=0,1,\dots,n$.
>
> **Quan hệ tương đương.** Mỗi phân hoạch cho một quan hệ tương đương, là quan hệ "ở cùng một khối với". Mỗi quan hệ tương đương đến từ đúng một phân hoạch. Vậy một tập hợp có $n$ phần tử có $B_n$ quan hệ tương đương.
>
> **Bảng tam giác.** Bắt đầu với số $1$. Mỗi hàng bắt đầu bằng số cuối của hàng trên, và mỗi số tiếp theo bằng số bên trái nó cộng với số nằm ngay trên số bên trái ấy. Hàng có $n$ số bắt đầu bằng $B_{n-1}$ và kết thúc bằng $B_n$.

$S(n,k)$ là số phân hoạch có đúng $k$ khối, ở câu chuyện 8.1. Vì sao mỗi quan hệ tương đương đến từ một phân hoạch? Hãy cho mỗi phần tử $a$ một nhóm, gồm tất cả những phần tử có quan hệ với $a$. Theo quy tắc đầu, $a$ ở trong nhóm của chính nó. Bây giờ giả sử nhóm của $a$ và nhóm của $b$ có chung phần tử $x$. Khi ấy $a$ có quan hệ với $x$, $x$ có quan hệ với $b$, nên $a$ có quan hệ với $b$, và phần tử nào có quan hệ với một trong hai thì cũng có quan hệ với phần tử kia. Vậy hai nhóm ấy là một.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quan hệ tương đương | Vần được chuyền từ câu này sang câu khác | Biết khi nào "giống nhau" chia được thành nhóm |
| $B_n$ | Bốn câu, mười lăm bài hát | Đếm mọi cách chia nhóm |
| Chữ cái theo thứ tự | Câu đầu là $a$, vần mới lấy chữ tiếp theo | Viết mỗi kiểu một lần |
| Hệ thức cho $B_{n+1}$ | "Những câu nào không vần với bạn?" | Tìm một số từ các số nhỏ hơn |
| Bảng tam giác | Hàng sau bắt đầu ở chỗ hàng trước dừng lại | Tìm các số chỉ bằng phép cộng |

## Thử nghĩ xem

1. Hãy viết bằng chữ cái những kiểu có đúng hai vần của khổ bốn câu. Có bao nhiêu kiểu, và trong bao nhiêu kiểu có một câu đứng riêng?
2. Hãy viết thêm một hàng cho bảng tam giác. $B_6$ bằng bao nhiêu?
3. Trong một nhóm người, quan hệ "biết tên của" thường vi phạm hai trong ba quy tắc. Đó là hai quy tắc nào, và nếu muốn dùng nó để chia nhóm thì hỏng ở đâu?

::: {.answers}
**Lời giải.** 1. $aaab$, $aaba$, $abaa$, $abbb$, $aabb$, $abab$, $abba$. Có bảy kiểu, và trong bốn kiểu đầu có một câu đứng riêng. 2. Hàng mới là $52,67,87,114,151,203$, vậy $B_6=203$. 3. Ta có thể biết tên một người không biết tên ta, và không nhất thiết biết tên bạn của bạn mình. Khi ấy nhóm của Alice có thể có Oliver, còn nhóm của Oliver lại không có Alice, hoặc có thêm những người khác. Các nhóm chồng lên nhau, và như thế không còn là phân hoạch.
:::

## Ghi chú lịch sử

**Năm mẩu trầm.** Từ thế kỷ mười sáu, người Nhật đã có một trò chơi trong đó khách lần lượt ngửi năm mẩu trầm đang cháy rồi nói những mẩu nào cùng một loại. Câu trả lời được vẽ bằng năm vạch đứng, những vạch cùng mùi thì nối với nhau ở đầu trên. Có $52$ dấu hiệu như thế, mỗi dấu mang tên một chương của *Truyện kể Genji*, bộ tiểu thuyết cổ của Murasaki Shikibu. Năm 1726, Yoshisuke Matsunaga viết về cách tính số dấu hiệu, và năm 1769 Yoriyuki Arima đố độc giả: bao nhiêu mẩu trầm thì cho $678\,570$ dấu hiệu? Đáp số là mười một.

*Nguồn: Xiaoling Dou, Hsien-Kuei Hwang và Chong-Yi Li, "Bell numbers in Matsunaga's and Arima's Genjiko combinatorics", Electronic Journal of Combinatorics 29, 2022, arXiv:2110.01156.*

**Vòng cung bên khổ thơ.** Năm 1589, George Puttenham xuất bản cuốn *The Arte of English Poesie*. Trong đó ông vẽ các câu thơ thành những vạch ngắn rồi nối các câu vần với nhau bằng vòng cung, như trong câu chuyện này. Với bốn câu, ông vẽ ba hình, là những hình mà câu nào cũng có đúng một câu vần với nó. Rồi ông nói rằng chỉ có hai hình là kiểu dành cho khổ bốn câu, vì hình thứ ba chỉ là hai cặp câu đặt cạnh nhau. Với năm câu, ông đếm được bảy kiểu và thấy vài kiểu nghe chói tai hơn các kiểu khác. Ông tìm những khổ thơ nghe hay, chứ không xét đủ $52$ kiểu.

*Nguồn: George Puttenham, "The Arte of English Poesie", 1589, quyển hai, Project Gutenberg eBook 16420.*
