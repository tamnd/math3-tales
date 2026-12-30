---
title: Nhân đôi thay vì đi bộ
form: 2
quote: "Cháu đang đếm đến bốn trăm mười hai. Thế rồi có người hỏi cháu có uống đường không."
by: "Oliver, bên một tách trà đã nguội"
---

Chiếc bàn trên lầu có chín mươi bảy ghế và một lọ muối, và cả hai con số đều là tại ông nội của bà Domgrun. Ông không muốn ai cãi nhau. Vì thế ông đặt ra một quy tắc. *Tối thứ 0, lọ muối đứng trước ghế 1. Tối sau, ai đang giữ lọ muối thì chuyển cho ghế có số gấp ba số ghế mình, đếm vòng quanh bàn.*

Lọ muối đi từ $1$ đến $3$, $9$, $27$ rồi $81$. Ba lần $81$ là $243$, tức là hai vòng và thêm $49$, nên tối thứ $5$ lọ muối ở ghế $49$. Sau $k$ tối, lọ muối đứng ở $3^k$ modulo $97$, trong đó $3^k$ là tích của $k$ số ba.

![Hình 1. Chiếc bàn chín mươi bảy ghế và năm lần chuyển đầu tiên của lọ muối.](figs/01-vi.svg)

Tối thứ $1000$ là tối đại tiệc. Bà Domgrun muốn cho bưng xúp đến đúng người có muối trước tiên, và trước giờ uống trà bà phải biết số ghế của người ấy. Oliver gọt bút chì rồi bắt đầu nhân ba. Có con đường nào đến tối thứ $1000$ mà không phải đi qua tất cả các tối trước đó không?

## Tối ở chính giữa

Giả sử có người biết lọ muối ở ghế nào vào tối thứ $500$, gọi ghế đó là $a$. Từ đấy còn $500$ tối nữa, và chừng ấy tối thì lại nhân thêm một lần $3^{500}$. Vậy ghế của tối thứ $1000$ là $a\cdot a$. Cô bé Alice ghi điều ấy ra giấy, và quãng đường chỉ còn một nửa. Tối thứ $500$ thì tính từ tối thứ $250$, còn tối thứ $250$ tính từ tối thứ $125$.

Số $125$ là số lẻ. Nhưng tối thứ $124$ tính được từ tối thứ $62$, sau đó chỉ còn một lần chuyển nữa: bình phương lên rồi nhân ba. Cứ thế Alice lần xuống đến tối thứ $1$, khi lọ muối ở ghế $3$, rồi mang các con số đi ngược lên.

| Tối | 1 | 3 | 7 | 15 | 31 | 62 | 125 | 250 | 500 | 1000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bước | | $a^2\cdot3$ | $a^2\cdot3$ | $a^2\cdot3$ | $a^2\cdot3$ | $a^2$ | $a^2\cdot3$ | $a^2$ | $a^2$ | $a^2$ |
| Ghế $a$ | 3 | 27 | 53 | 85 | 44 | 93 | 48 | 73 | 91 | 36 |

![Hình 2. Mười bốn phép nhân để đến tối thứ 1000. Mỗi mũi tên là một lần bình phương, mỗi vòng tròn là thêm một lần chuyển, tức là nhân ba.](figs/02-vi.svg)

Có chín lần bình phương và năm lần nhân với $3$, tổng cộng mười bốn phép nhân thay cho $999$. Cách này gọi là **bình phương liên tiếp**. Số thứ tự của tối thì gấp đôi, còn số ghế thì bình phương. Oliver ngó qua vai cô rồi đem số ghế ra gấp đôi luôn, và từ $91$ cậu được $85$. Nhưng năm trăm tối nữa đâu có đưa lọ muối đi thêm $91$ ghế. Năm trăm tối ấy nhân số ghế lên.

Các con số vẫn nhỏ, vì nhân xong lần nào ta cũng quay về bàn lần ấy. Số ghế lớn nhất là $96$, nên bình phương không vượt quá $9216$. Nếu không làm vậy thì phải viết hẳn $3^{1000}$ ra, một số có $478$ chữ số, rồi mới chia.

::: {.verse}
**Một nửa**

| Một người ghi hết từng đêm,
| Ghế này ghế nọ, lại thêm một dòng.
| Người kia chia nửa là xong,
| Nửa rồi lại nửa, đường vòng hóa ngang.
| Bốn trăm mười mấy bước sang,
| Ấm trà đã ủ, cậu đang đếm hoài.
| Nghìn đêm nào có là dài,
| Chia đôi, chia nữa, chỉ vài lượt thôi.
:::

## Bà Domgrun và những quả cân

Kết quả nào mới tìm ra bằng một cách thì bà Domgrun chưa tin. Bà có một chiếc cân đĩa với các quả cân $1,2,4,8$ và cứ thế, quả sau nặng gấp đôi quả trước, mỗi loại đúng một quả. Bà đặt $1000$ lên cân: $512+256+128+64+32+8$. Rồi bà bình phương chín lần và được số ghế của các tối ấy.

| Tối | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ghế | 3 | 9 | 81 | 62 | 61 | 35 | 61 | 35 | 61 | 35 |

![Hình 3. Những quả cân hợp thành 1000 và số ghế ứng với từng quả. Tích của sáu số ghế ấy cho ghế của tối thứ 1000.](figs/03-vi.svg)

Tích của sáu số là $62\cdot35\cdot61\cdot35\cdot61\cdot35$. Mà $61\cdot35=2135=22\cdot97+1$ thì ở ghế $1$. Vì thế hai cặp biến mất, chỉ còn $62\cdot35=2170=22\cdot97+36$. Lại là ghế $36$. Cách này cũng mất chín lần bình phương và năm phép nhân.

Đường đi như thế dài đến đâu? Mỗi lần số tối gấp đôi, ta chỉ phải làm thêm một hoặc hai phép nhân.

| Tối thứ | Đi bộ | Nhân đôi |
|---:|---:|---:|
| 100 | 99 | 8 |
| 1000 | 999 | 14 |
| 1 000 000 | 999 999 | 25 |
| 1 000 000 000 | 999 999 999 | 41 |

Có một lối tắt nữa nghe rất hợp lý, nhưng lại là cái bẫy. Trọn vòng thì bỏ đi được, vậy sao không thu nhỏ số $1000$ trước đã? Oliver bỏ đi mười vòng $97$, còn lại tối thứ $30$, và cậu tìm ra ghế $47$. Thế nhưng các tối không quay vòng cùng với các ghế. Theo định lý Fermat nhỏ thì $3^{96}$ bằng $1$, nên số tối phải bỏ theo từng vòng $96$. Còn lại tối thứ $40$, và tối ấy lọ muối ở ghế $36$.

## Ổ khóa và phép thử

Thư từ trên mạng được khóa bằng những lũy thừa như thế. Theo phương pháp RSA, người ta nâng một số lên lũy thừa modulo $n$, và $n$ thường có chừng $600$ chữ số. Số mũ cũng có thể dài như vậy. Đem số mũ ấy lên cân thì cần khoảng $2000$ quả cân, tức là nhiều nhất $4000$ phép nhân. Máy tính làm xong trước khi bạn tìm thấy kính của mình. Còn đi bộ thì không bao giờ tới.

Cách này còn cho một phép thử số nguyên tố nhanh hơn phép thử của Wilson. Nếu $n$ là số nguyên tố lẻ thì $2^{n-1}$ chia cho $n$ dư $1$. Với $91$, Alice tìm được $2^{90}\equiv64$ sau chín phép nhân. Vậy $91$ không phải số nguyên tố, và cô biết điều đó dù chưa thấy một ước nào. Chiều ngược lại thì phải cẩn thận: $2^{340}$ chia cho $341$ đúng là dư $1$, mà $341=11\cdot31$. Trượt phép thử thì chắc chắn không phải số nguyên tố. Qua được thì mới chỉ có thể là số nguyên tố.

## Đường về

"Tối đại tiệc, tôi muốn lọ muối đứng trước ghế của tôi," bà Domgrun nói, "mà tôi ngồi ghế $1$." Muốn vậy, lọ muối phải xuất phát từ một ghế $x$ khác, với $36x\equiv1\pmod{97}$. Đó là nghịch đảo của $36$. Dò từng ghế thì có thể mất tới chín mươi sáu phép nhân. Alice lấy thuật toán Euclid trong truyện về sợi dây ra dùng, và dưới mỗi số dư cô ghi xem đó là mấy lần $36$, không kể các vòng trọn.

| Số dư | 97 | 36 | 25 | 11 | 3 | 2 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| mấy lần $36$ | 0 | 1 | $-2$ | 3 | $-8$ | 27 | $-35$ |

Số $25$ là $97-2\cdot36$, tức là $-2$ lần $36$. Số $11$ là $36-25$, tức là $1-(-2)=3$ lần. Hàng trên làm gì thì hàng dưới làm y như thế. Cuối cùng $1$ là $-35$ lần $36$, và $-35$ là ghế $62$.

![Hình 4. Hai hàng cùng đi với nhau. Mỗi số bằng số đứng trước hai chỗ, trừ đi số đứng ngay trước nhân với số ghi bên dưới.](figs/04-vi.svg)

Cách này cũng nhanh, vì mỗi số dư chưa bằng một nửa số đứng trước hai chỗ. Bà Domgrun mang lọ muối đến ghế $62$ và không nói với ai.

## Con đường đã đi

![Hình 5. Từ một lọ muối đến con đường mười bốn phép nhân.](figs/05-vi.svg)

Lúc uống trà, Oliver đang ở tối thứ $412$, ghế $16$. Cậu cầm tách bằng một tay, tay kia vẫn viết. Mười hai giờ kém mười lăm đêm thì cậu đến tối thứ $1000$, ghế $36$. Thế là cả ba người có cùng một con số, còn cậu thì có thêm một bản danh sách dài bốn mươi tờ.

::: {.verse}
**Lọ muối**

| Muối đi từng đêm một,
| Đến hai, chín, tám rồi.
| Riêng ghế năm chẳng ghé,
| Ghế năm chờ, vẫn ngồi.
|
| Ghế bảy nhìn, ghế mười
| Đêm nào cũng ngó theo.
| Bát xúp còn nghi ngút
| Mà lọ muối đi vèo.
:::

Bản danh sách biết một điều mà mười bốn phép nhân không biết. Tối thứ $48$, lọ muối đã về lại ghế $1$, và từ đó mọi thứ lặp lại. Lọ muối chỉ ghé $48$ ghế, một nửa trong số $96$ ghế khác ghế $0$. Khách ngồi ghế $5$, $7$ và $10$ thì ăn xúp nhạt từ thời ông nội đến giờ.

![Hình 6. Chín mươi bảy ghế, viết thành hàng. Ô tô đậm là ghế có muối. Có bốn mươi tám ghế như vậy, và bốn mươi tám ghế khác vẫn đang chờ. Ghế 0 không tính.](figs/06-vi.svg)

Bốn mươi tám và bốn mươi tám, có phải tình cờ không? Vì sao lọ muối chỉ ghé đúng một nửa số ghế?

## Bí mật toán học

> **Bình phương liên tiếp.** Cho $e=2f$ hoặc $e=2f+1$. Khi đó $a^e=(a^f)^2$ hoặc $a^e=(a^f)^2\cdot a$. Sau mỗi phép nhân ta lấy số dư modulo $n$.
>
> **Số phép tính.** Giả sử $e$ có $L$ chữ số nhị phân, trong đó $s$ chữ số là $1$. Khi đó $L-1$ lần bình phương và $s-1$ phép nhân với $a$ là đủ, tổng cộng nhiều nhất $2\log_2e$.
>
> **Thu nhỏ số mũ.** Nếu $\gcd(a,n)=1$ và $e\equiv e'\pmod{\varphi(n)}$ thì $a^e\equiv a^{e'}\pmod n$. Số mũ thu nhỏ được modulo $\varphi(n)$, còn modulo $n$ thì nói chung không được.
>
> **Nghịch đảo bằng thuật toán Euclid.** Bắt đầu với hai cặp $(n,0)$ và $(a,1)$. Từ hai cặp $(r,c)$ và $(r',c')$ lập cặp $(r-qr',\,c-qc')$, trong đó $q$ là thương nguyên của $r$ chia cho $r'$. Cặp nào cũng có $r\equiv ca\pmod n$. Khi $r=1$ thì $c$ là nghịch đảo của $a$.

Cách đọc các ký hiệu: $a^e$ đọc là "a mũ e", và $e$ là số mũ. Chữ số nhị phân là các chữ số $0$ và $1$ khi ta đếm theo hai. Với $1000$ thì đó là $1111101000$, cho biết những quả cân nào nằm trên đĩa. Số $\log_2e$ cho biết phải nhân đôi bao nhiêu lần để đi từ $1$ đến $e$. Dấu phẩy trên như trong $e'$ chỉ để có thêm một tên gọi khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bình phương liên tiếp | Tối ở chính giữa | Đến được lũy thừa lớn sau ít bước |
| Chữ số nhị phân | Những quả cân của bà Domgrun | Biết cần những bình phương nào |
| Lấy số dư sau mỗi phép nhân | Không bao giờ vượt quá $9216$ | Giữ cho các số nhỏ |
| Số mũ modulo $\varphi(n)$ | Số tối bỏ theo vòng 96 | Rút ngắn số mũ mà không sai |
| Thuật toán Euclid thêm hàng thứ hai | Lọ muối xuất phát từ ghế 62 | Tìm nghịch đảo mà không phải dò |

## Thử nghĩ xem

1. Tính $3^{45}$ modulo $101$. Chia đôi dần thì được $45,22,11,5,2,1$. Bạn cần bao nhiêu phép nhân?
2. Tìm nghịch đảo của $7$ modulo $20$ bằng cách viết hai hàng.
3. Hai mặt số cũng ghép được từng bước. Một số chia cho $3$ dư $2$, chia cho $5$ dư $3$, chia cho $7$ dư $2$. Hãy bắt đầu từ $2$, cộng thêm từng $3$ đến khi đúng với $5$, rồi cộng thêm từng $15$ đến khi đúng với $7$.

::: {.answers}
**Lời giải.** 1. Các ghế lần lượt là $3$, $9$, $41$, $94$, $49$ và $32$, ứng với số mũ $1,2,5,11,22,45$. Đó là năm lần bình phương và ba phép nhân với $3$, tất cả là tám. 2. Các số dư là $20,7,6,1$, và hàng dưới là $0,1,-2,3$. Vậy nghịch đảo là $3$, và $3\cdot7=21$. 3. $2$, $5$, $8$: số $8$ đúng với $3$ và với $5$. Rồi $8$, $23$: số $23$ đúng cả với $7$, vì $23=3\cdot7+2$. Cộng thêm $15$ thì số dư khi chia cho $3$ và cho $5$ không đổi.
:::

## Ghi chú lịch sử

**Còn cách nào ngắn hơn không?** Bình phương liên tiếp cần sáu phép nhân để đến $x^{15}$. Thật ra năm là đủ: $x^2$, $x^3$, $x^6$, $x^{12}$ và $x^{15}$, vì $15=12+3$. Một dãy số mũ như vậy, trong đó mỗi số là tổng của hai số đứng trước, gọi là chuỗi cộng. Một phỏng đoán năm 1937 nêu ra số bước lúc nào cũng đủ để đến $2^n-1$, và năm 2005 Neill Clift báo rằng điều ấy đúng với mọi $n$ nhỏ hơn $5\,784\,689$. Một phỏng đoán mạnh hơn thì nói rằng ít bước hơn thế là không bao giờ đủ. Ngày 1 tháng 7 năm 2024, chính ông đã bác bỏ phỏng đoán này. Hóa ra tìm cách lười nhất cũng là một công việc rất dài.

*Nguồn: Achim Flammenkamp, "Shortest Addition Chains", trang web.*

**Mười bảy phép nhân.** Ai khóa một lá thư bằng RSA cũng phải nâng lên lũy thừa với số mũ công khai. Số mũ ấy thường là $65\,537$. Trông như chọn bừa, nhưng viết theo nhị phân thì đó là $10000000000000001$, vì số này bằng $2^{16}+1$. Bà Domgrun chỉ cần hai quả cân. Như vậy là mười sáu lần bình phương và thêm một phép nhân. Năm 1999, Dan Boneh viết rằng với số mũ này chỉ mất $17$ phép nhân, trong khi một số mũ chọn ngẫu nhiên cần khoảng $1000$. Có người đã nghĩ cho kẻ phải ngồi tính.

*Nguồn: Dan Boneh, "Twenty Years of Attacks on the RSA Cryptosystem", Notices of the American Mathematical Society 46, 1999.*
