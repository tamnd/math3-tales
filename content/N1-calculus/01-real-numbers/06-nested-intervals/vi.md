---
title: Những chiếc hộp khép dần
form: 2
quote: "Xin nhẹ tay. Bên trong có một cái hộp. Bên trong hộp có gì: xem hộp."
by: "Nhãn dán trên một bưu kiện ở bến thứ nhất"
---

Bưu kiện đề gửi giáo sư Abel, dài một mét, và bà Fenoth nhất định không cho xuống đò. Người lái đò ở bến thứ nhất chở gì cũng phải điền tờ khai. "Bên trong có gì?" tờ khai hỏi. Chưa thấy tận mắt thì bà chưa ghi.

Thế là họ mở hộp ra trên bàn. Trong hộp có một cái hộp, chỉ dài bằng nửa hộp ngoài. Trong cái ấy lại có một cái hộp nữa, dài bằng nửa cái thứ hai. Dọc theo cạnh mỗi hộp, ai đó đã in một đoạn thước dây, nhờ vậy mà thấy được chúng nằm ở đâu: hộp thứ nhất từ vạch $1$ đến vạch $2$, hộp thứ hai từ $1$ đến $1{,}5$. Có một tấm thiệp ghi rằng món quà của giáo sư nằm trong *tất cả* các hộp, và không có hộp nào là hộp cuối cùng.

"Thế thì rỗng rồi," Oliver nói. Bà Fenoth cầm bút chì chờ trên tờ khai. Bưu kiện rỗng được chở miễn phí, bưu kiện có đồ thì một xu. Rốt cuộc trong ấy có gì không?

## Những đầu hộp biết đi

Alice ghi lại mấy hộp đầu tiên.

| Hộp | Đầu trái | Đầu phải | Độ dài |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 1 | 1,5 | 1/2 |
| 3 | 1,25 | 1,5 | 1/4 |
| 4 | 1,375 | 1,5 | 1/8 |
| 5 | 1,375 | 1,4375 | 1/16 |

![Hình 1. Những hộp đầu tiên của bưu kiện, hộp sau nằm trong hộp trước. Hai tấm ván ở hai đầu cũng thuộc về hộp.](figs/01-vi.svg)

Oliver giải thích vì sao trong ấy phải rỗng. Hộp sau chật hơn hộp trước. Đến cuối cùng thì hết chỗ, mà hết chỗ thì còn đặt quà vào đâu. Nghe có lý, và giá mà có cái "cuối cùng" ấy thì đã thành một chứng minh. Nhưng làm gì có hộp cuối cùng để mở ra mà thấy nó rỗng. Mở hộp nào ra cũng còn chỗ. Câu hỏi là về tất cả các hộp cùng một lúc: có điểm nào nằm trong hộp thứ nhất, cả trong hộp thứ hai, thứ ba, và trong mọi hộp sau đó không?

Mỗi hộp là một khúc của đường thẳng, kể cả hai đầu. Khúc ấy được viết là $[a;b]$ và gồm mọi $x$ có $a\le x\le b$. Người ta gọi đó là một **đoạn**. Nếu hộp sau nằm trong hộp trước thì ta nói các hộp **lồng nhau**. Số thứ tự của hộp được viết nhỏ ở dưới chữ: hộp thứ $n$ là $[a_n;b_n]$.

Bây giờ bạn hãy đọc bảng từ trên xuống. Đầu trái không bao giờ lùi sang trái. Đầu phải không bao giờ lùi sang phải. Và không đầu trái nào vượt qua được một đầu phải, dù là đầu phải của một hộp khác hẳn. Lấy đầu trái của hộp $3$ và đầu phải của hộp $5$ mà xem. Hộp $5$ nằm trong hộp $3$, nên đầu trái của hộp $5$ không ở trước $1{,}25$, còn đầu phải của hộp $5$ lại ở xa hơn đầu trái của chính nó. Trong hai hộp thì luôn có một hộp nằm trong hộp kia, nên với hai hộp bất kỳ chuyện cũng như vậy.

![Hình 2. Các đầu trái đi sang phải, các đầu phải đi sang trái, và không bên nào vượt qua bên nào. Điểm đầu tiên mà không đầu trái nào vượt qua là s.](figs/02-vi.svg)

Vậy các đầu trái là một đám đông đi sang phải, và mỗi đầu phải là một điểm mà không ai trong đám ấy vượt qua. Đến đây Alice nhìn lên tường. Trên chiếc đinh thứ mười hai có treo quy tắc về những đám đông như thế, tức là tiên đề về tính đầy đủ: nếu có một điểm không ai vượt qua thì có một điểm đầu tiên như vậy. Gọi $s$ là điểm đầu tiên mà không đầu trái nào vượt qua. Nó nằm ở đâu?

- Nó không ở trước đầu trái nào, vì không đầu trái nào vượt qua nó.
- Nó không ở sau đầu phải nào, vì mỗi đầu phải cũng là một điểm không ai vượt qua, mà $s$ là điểm đầu tiên trong số đó.

Vậy $s$ nằm giữa hai đầu của mỗi hộp, nghĩa là nằm trong tất cả các hộp. Đó là **tính chất dãy đoạn lồng nhau**: các hộp có đủ hai đầu, lồng vào nhau không dứt, bao giờ cũng có một điểm chung.

"Một điểm," bà Fenoth ghi vào tờ khai. Rồi bà dừng bút. Có đúng là một không?

## Trong ấy có mấy món quà

Giả sử trong bưu kiện có hai món quà, ở hai điểm khác nhau, cách nhau một khoảng $d$. Cả hai đều nằm trong mọi hộp. Thế thì hộp nào cũng phải dài ít nhất là $d$. Nhưng độ dài các hộp cứ giảm đi một nửa. Hộp thứ mười một đã ngắn hơn một phần nghìn mét, và bạn đưa ra số nào lớn hơn $0$ thì cũng có hộp ngắn hơn số ấy. Vậy có một hộp quá ngắn, không đủ chỗ cho cả hai.

![Hình 3. Hai điểm cách nhau d không thể cùng nằm trong một hộp ngắn hơn d.](figs/03-vi.svg)

Thế là bưu kiện chứa đúng một điểm. Giáo sư nhận ra ngay, vì các vạch trên thước dây là của một người quen cũ. Bình phương các đầu trái thì luôn được số bé hơn $2$, bình phương các đầu phải thì được số lớn hơn $2$. Điểm nằm trong mọi hộp là $\sqrt2$. Nhân ngày sinh nhật, một đồng nghiệp đã tặng ông một điểm trên đường thẳng, và gói rất cẩn thận.

Nếu độ dài không giảm về $0$ thì sao? Ta lấy các hộp từ $-\frac1n$ đến $1+\frac1n$. Chúng cũng ngắn dần, nhưng không bao giờ ngắn xuống tới $1$. Nằm trong tất cả các hộp ấy là cả một khúc từ $0$ đến $1$, kể cả hai đầu. Tính chất trên vẫn đúng, có điều món quà to hơn.

![Hình 4. Những hộp luôn dài hơn 1. Thứ nằm trong tất cả các hộp là cả một khúc của đường thẳng.](figs/04-vi.svg)

## Bưu kiện của Oliver

Oliver cũng muốn gửi một bưu kiện, và để đỡ tốn gỗ, cậu bỏ hai tấm ván ở hai đầu. Hộp thứ nhất của cậu từ $0$ đến $1$, hộp thứ hai từ $0$ đến $\frac12$, hộp thứ ba từ $0$ đến $\frac13$, cứ thế mãi. Hộp nào cũng bắt đầu ở $0$, nhưng ở $0$ không có ván, đầu kia cũng không, nên hai đầu không thuộc về hộp. Một khúc như thế gọi là một **khoảng**, viết với dấu ngoặc tròn là $(0;\frac1n)$.

Rồi cậu bỏ quà vào. Món quà là một hạt đậu bé tí, cậu đặt ở vạch $0{,}1$. Trong chín hộp đầu, hạt đậu nằm yên. Hộp $10$ đi từ $0$ đến $0{,}1$, không kể hai đầu, và thế là hạt đậu ở ngoài. Cậu dời nó đến $0{,}01$ thì hộp $100$ làm rơi. Đặt gần $0$ đến đâu thì cũng có hộp quá ngắn, vì $\frac1n$ xuống thấp hơn bất kỳ số nào lớn hơn $0$. Còn ngay tại $0$ thì hạt đậu chưa bao giờ ở trong hộp.

::: {.verse}
**Quà của Oliver**

| Cậu đem đóng hộp gửi quà,
| Hai đầu không ván, gọi là nhẹ thôi.
| Đặt vào hạt đậu, xong rồi,
| Chưa qua mười hộp, đậu rơi ra ngoài.
| Dời vào sát vạch, vẫn sai,
| Đậu nằm thêm được ít ngày rồi lăn.
| Đặt ngay đầu hộp, hụt chân,
| Vì đầu có ván nào ngăn giữ đâu.
| Buộc dây cẩn thận trước sau,
| Lắc lên nghe thử hồi lâu, chẳng gì.
| Ngoài thùng nắn nót cậu ghi:
| "Hộp này rỗng tuếch. Tôi thì biết ngay."
:::

![Hình 5. Hộp của Oliver không có hai đầu. Hạt đậu ở 0,1 bị rơi ở hộp thứ 10, hạt nào nằm gần 0 hơn thì rơi muộn hơn.](figs/05-vi.svg)

Còn nhiều cách khác để gửi đi một bưu kiện rỗng. Nếu hộp có đầu trái rồi chạy mãi về bên phải, ta viết là $[n;+\infty)$. Ký hiệu $+\infty$, đọc là "dương vô cực", không phải là một số, cũng không phải là một điểm. Nó chỉ nói rằng bên phải không có đầu. Các hộp $[1;+\infty)$, $[2;+\infty)$, $[3;+\infty)$ lồng nhau, và hộp nào cũng dài vô tận. Nhưng điểm nào rồi cũng bị một số nguyên vượt qua, nên không có gì nằm trong tất cả các hộp.

Còn nếu trên đường thẳng chỉ có phân số thì ngay cả bưu kiện của giáo sư cũng rỗng. Các hộp khép lại quanh $\sqrt2$, mà ở đó không có phân số nào.

| Các hộp | Thiếu cái gì | Nằm trong tất cả các hộp |
|---|---|---|
| $[a_n;b_n]$, mỗi lần ngắn đi một nửa | không thiếu gì | đúng một điểm |
| $[-\frac1n;1+\frac1n]$ | độ dài không về $0$ | khúc $[0;1]$ |
| $(0;\frac1n)$ | hai đầu | không có gì |
| $[n;+\infty)$ | đầu phải | không có gì |
| như dòng đầu, trên đường thẳng chỉ có phân số | quy tắc thứ mười hai | không có gì |

## Địa chỉ bằng chữ số

Bạn đã dùng loại bưu kiện này từ hồi nhỏ, vì mỗi số thập phân là một bưu kiện như thế. Lấy lại $\sqrt2=1{,}4142\ldots$, nhưng lần này chia mỗi hộp thành mười phần bằng nhau chứ không chia đôi. Chữ số $1$ trước dấu phẩy nói: trong hộp $[1;2]$. Chữ số đầu tiên sau dấu phẩy là $4$, cho biết phải mở phần nào trong mười phần ấy: $[1{,}4;1{,}5]$. Đó là phần thứ năm, vì phần đầu tiên mang số $0$. Chữ số tiếp theo nói $[1{,}41;1{,}42]$. Hộp sau dài bằng một phần mười hộp trước.

![Hình 6. Các chữ số của một số cho biết phải mở hộp nào trong mười hộp nhỏ.](figs/06-vi.svg)

Vậy ai viết ra một hàng chữ số không dứt, bất kể là những chữ số gì, người ấy đã gói một bưu kiện có đúng một điểm ở trong. Mỗi hàng chữ số là một số.

Chiều ngược lại cũng đúng. Lấy một điểm bất kỳ trong hộp $[1;2]$. Mười phần ghép lại kín cả hộp, nên điểm ấy nằm trong một phần nào đó. Phần ấy lại gồm mười phần nhỏ hơn, cứ thế mãi, và bước nào điểm ấy cũng có thêm một chữ số. Nếu nó nằm đúng ranh giới của hai phần thì ta quy ước lấy phần bên phải, phần bắt đầu từ điểm ấy. Chẳng hạn $1{,}25$ nằm trong $[1{,}2;1{,}3]$, rồi trong $[1{,}25;1{,}26]$, và từ đó về sau luôn nằm trong phần đầu tiên. Hàng chữ số của nó là $1{,}25000\ldots$, cũng không dứt. Vậy điểm nào trên đường thẳng cũng có địa chỉ.

Nhờ vậy mà xử được một vụ cãi nhau mà hầu như lớp học nào cũng có lần xảy ra. Số $0{,}999\ldots$, toàn chữ số chín, nằm ở đâu? "Trước số $1$ một sợi tóc," Oliver nói. Ta thử mở ra xem. Các hộp là $[0{,}9;1]$, rồi $[0{,}99;1]$, rồi $[0{,}999;1]$. Số $1$ nằm trong tất cả, vì nó là đầu phải. Độ dài của chúng giảm về $0$, nên trong bưu kiện chỉ có một điểm. Do đó

$$0{,}999\ldots=1.$$

![Hình 7. Bưu kiện của số 0,999..., hàng dưới vẽ to gấp mười hàng trên. Số 1 là đầu phải của mọi hộp, và ngoài nó ra không có gì nằm trong tất cả các hộp.](figs/07-vi.svg)

Số $1$ có hai địa chỉ, thế thôi. Oliver muốn có một sợi tóc ở giữa thì phải nói sợi tóc dày bao nhiêu, và sẽ có một hộp mỏng hơn sợi tóc ấy.

Chữ số còn giúp phân biệt phân số với những số khác. Khi chia $1$ cho $7$, sau mỗi bước còn lại một số dư bé hơn $7$. Chỉ có bảy số dư như thế, nên phải có một số quay lại, và từ đó mọi thứ lặp lại từ đầu: $\frac17=0{,}142857\,142857\ldots$ Với mọi phân số, chuyện cũng như vậy. Với $\frac14$ thì sau hai bước số dư là $0$, và từ đó số dư $0$ quay lại mãi: $\frac14=0{,}25000\ldots$, chữ số lặp lại là chữ số $0$. Vậy hàng chữ số $0{,}101001000100001\ldots$, mỗi lần thêm vào một chữ số $0$, không phải là phân số, vì nó không bao giờ lặp lại.

Có những chương trình máy tính cố ý tính theo kiểu này. Chúng không giữ một số đã làm tròn mà giữ hai đầu, và ở mỗi bước đều lo sao cho giá trị đúng vẫn nằm ở giữa. Tính toán để xây cầu mà có được một cái hộp chắc chắn chứa kết quả đúng thì ai cũng yên tâm hơn.

## Con đường đã đi

![Hình 8. Từ một bưu kiện đến địa chỉ cho mỗi điểm.](figs/08-vi.svg)

"Bên trong: một điểm," bà Fenoth ghi. "Chiều dài: không. Cân nặng: không." Bà vẫn lấy một xu, tính tiền giấy gói. Giáo sư ngồi ở ghế dài cạnh bờ nước, đọc lại tấm thiệp. Mặt sau có mấy dòng:

::: {.verse}
**Tìm nhà**

| Nhà tôi giữa một và hai,
| Bác đưa thư nhớ, chớ sai lối vào.
| Có mười cái ngõ, chọn nào?
| Ngõ mang số bốn, rẽ vào là ra.
| Bên trong lại có mười nhà,
| Gõ nhà số một, lại ra mười gian.
| Mỗi gian lại có mười ngăn,
| Bác ngồi mép nước, băn khoăn một mình:
| "Đường đi tôi thuộc phân minh,
| Mà tìm cái cửa, thật tình, chưa ra."
:::

Alice thích nhất là điểm nào trên đường thẳng cũng có địa chỉ, và địa chỉ nào cũng dẫn tới một điểm. Thế thì có thể gom các địa chỉ vào một cuốn sổ, cô nghĩ: dòng một ghi điểm thứ nhất, dòng hai ghi điểm thứ hai, cứ thế mãi. Cuốn sổ sẽ không bao giờ viết xong, nhưng điểm nào cũng có một dòng. Hay là không?

## Bí mật toán học

> **Đoạn và khoảng.** $[a;b]$ là tập mọi $x$ có $a\le x\le b$, gọi là **đoạn**. $(a;b)$ là tập mọi $x$ có $a<x<b$, gọi là **khoảng**. $[a;+\infty)$ là tập mọi $x\ge a$.
>
> **Tính chất dãy đoạn lồng nhau.** Cho các đoạn $[a_1;b_1]\supseteq[a_2;b_2]\supseteq[a_3;b_3]\supseteq\dots$ Khi đó có một điểm nằm trong tất cả các đoạn ấy. Mọi điểm như vậy hợp thành đoạn $[s;t]$ với $s=\sup a_n$ và $t=\inf b_n$.
>
> **Một điểm.** Nếu với mỗi $\varepsilon>0$ có một đoạn ngắn hơn $\varepsilon$, thì có đúng một điểm như vậy.
>
> **Số thập phân.** Gọi $D_k$ là $d_0{,}d_1d_2\ldots d_k$, tức là số bị cắt sau $k$ chữ số thập phân. Các đoạn $[D_k;\ D_k+\frac1{10^k}]$ lồng nhau, và độ dài của chúng giảm về $0$. Số thập phân vô hạn $d_0{,}d_1d_2d_3\ldots$ là điểm duy nhất nằm trong tất cả các đoạn ấy.

Cách đọc các ký hiệu: $\supseteq$ nghĩa là "chứa". $\sup$ là cận trên đúng, tức là điểm đầu tiên không ai vượt qua, còn $\inf$ là cận dưới đúng, cũng là chuyện ấy nhìn từ phía bên kia.

Vì sao lại là $[s;t]$? Điểm $x$ nằm trong mọi hộp khi không đầu trái nào ở sau nó và không đầu phải nào ở trước nó. Điều thứ nhất nói $x\ge s$, điều thứ hai nói $x\le t$.

Tính chất này cần các đoạn, tức là những hộp có ván ở cả hai đầu. Nó cũng cần tiên đề về tính đầy đủ, và mạnh gần bằng chính tiên đề ấy. Giả sử một trường sắp thứ tự có tính chất này, và ở đó những bước đều nhau vượt qua được mọi điểm. Lấy một tập có cận trên, rồi lấy một hộp đi từ một phần tử của tập đến cận trên ấy. Chia đôi hộp. Nửa bên phải có phần tử của tập thì giữ nửa bên phải, không có thì giữ nửa bên trái. Độ dài các hộp giảm về $0$, và điểm duy nhất nằm trong tất cả các hộp là cận trên đúng của tập. Vậy tiên đề về tính đầy đủ cũng đúng ở đó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Dãy đoạn lồng nhau | Bưu kiện chứa toàn bưu kiện | Bắt được một số chưa gọi được tên |
| $s=\sup a_n$ | Điểm đầu tiên không đầu trái nào vượt qua | Chứng tỏ bưu kiện không rỗng |
| Độ dài giảm về $0$ | Cái hộp quá ngắn cho hai món quà | Chứng tỏ chỉ có một điểm |
| Khoảng | Hạt đậu rơi ra ngoài | Hiểu vì sao cần hai đầu |
| $0{,}999\ldots=1$ | Một điểm, hai địa chỉ | Biết ba dấu chấm nghĩa là gì |

## Thử nghĩ xem

1. Cái gì nằm trong tất cả các hộp $[2-\frac1n;\ 2+\frac1n]$? Nếu bỏ ván ở hai đầu thì sao?
2. Hãy viết ba hộp thập phân đầu tiên của $\frac23$, và cho biết hộp thứ ba dài bao nhiêu.
3. Có người quả quyết rằng các hộp lồng nhau mà thiếu ván ở đầu thì rốt cuộc bao giờ cũng rỗng. Hãy tìm một bưu kiện gồm toàn khoảng mà bên trong vẫn có gì đó.

::: {.answers}
**Lời giải.** 1. Chỉ có số $2$, vì độ dài $\frac2n$ giảm về $0$. Bỏ hai đầu thì cũng vẫn thế, vì $2$ không bao giờ là một đầu. 2. $\frac23=0{,}666\ldots$, nên các hộp là $[0{,}6;0{,}7]$, $[0{,}66;0{,}67]$ và $[0{,}666;0{,}667]$. Hộp thứ ba dài $0{,}001$. 3. Các hộp $(-\frac1n;\frac1n)$ là những khoảng, và $0$ nằm trong tất cả. Thiếu hai đầu thì bưu kiện *có thể* rỗng, chứ không nhất thiết phải rỗng.
:::

## Ghi chú lịch sử

**Cuốn sách nhỏ cho người đo thùng rượu.** Năm 1585, Simon Stevin cho in một tập sách hai mươi chín trang, tên là La Thiende, nghĩa là "phần mười". Sách giảng về số thập phân, viết cho người ngắm sao, người đo đất, thợ làm thảm, người đo thùng rượu, người đúc tiền và mọi hạng lái buôn. Stevin không phải là người nghĩ ra số thập phân. Người Ả Rập và người Trung Quốc đã dùng từ lâu, nhưng nhờ ông mà châu Âu bắt đầu dùng. Trong cách viết của ông chỉ có những số thập phân hữu hạn, và có người không chịu dùng vì đến $\frac13$ cũng không viết được cho đúng. Một hàng chữ số không dứt cần một lời hứa rằng ở cuối đường có một cái gì đó. Lời hứa ấy chính là chuyện những chiếc hộp trong truyện.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Simon Stevin" và "The real numbers: Pythagoras to Stevin", MacTutor History of Mathematics Archive.*
