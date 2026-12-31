---
title: Những vòng múa trên cầu tàu
form: 2
quote: "Tôi không bao giờ múa. Tôi nằm vào giữa, thế là tất cả bọn họ múa quanh tôi."
by: "Euclid, con mèo thông thạo mọi cầu tàu"
---

Điệu múa của dân bến thuyền chỉ có một luật. Khi nhạc nổi lên, mỗi người đưa tay phải nắm lấy một bàn tay trái, tay trái của ai cũng được miễn là chưa có ai nắm, rồi giữ cho đến khi nhạc dừng. Chẳng ai sắp đặt gì. Vậy mà nửa phút sau, trên cầu tàu đã có những vòng tròn. Bác thợ bánh nắm tay cô đưa thư, cô nắm tay bác làm vườn, còn bác làm vườn nắm tay bác thợ bánh. Bác thợ may và Alice nắm tay nhau, bác thợ đồng hồ và Oliver cũng thế. Cô giáo dạy đàn tìm mãi chỉ còn bàn tay trái của chính mình. Cô nắm lấy nó, và trông cô rất hài lòng với bạn múa của mình.

Oliver muốn được dẫn đầu điệu múa. Lúc nghỉ, cậu nhờ vòng của bác thợ bánh cứ nắm tay thêm một lát rồi đi lần theo các bàn tay để xem ai đứng đầu. Cậu bắt đầu từ bác thợ bánh, đi qua cô đưa thư, qua bác làm vườn, và lại gặp một bác thợ bánh. Cậu đi tiếp, rồi lại một cô đưa thư. Gặp đến bác thợ bánh thứ bảy thì cậu phải ngồi xuống.

Những bàn tay như thế có luôn khép lại thành vòng không? Và nếu mỗi cách nắm tay của cả nhóm kể là một điệu múa thì có bao nhiêu điệu?

## Vì sao không ai bị bỏ ra ngoài

Người múa mang số trên áo phao. Bác thợ bánh số $1$, bác thợ may số $2$, bác làm vườn số $3$, cô đưa thư số $4$, bác thợ đồng hồ số $5$, cô giáo dạy đàn số $6$. Alice nhận số $7$, Oliver số $8$. Khi ấy điệu múa là một bảng.

| Người múa | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| nắm tay trái của | 4 | 7 | 1 | 3 | 8 | 6 | 2 | 5 |

Ở hàng thứ hai, mỗi số có mặt một lần, vì mỗi bàn tay trái được nắm một lần. Đó là một **hoán vị**, tức là một cách sắp thứ tự tám số.

![Hình 1. Điệu múa vẽ bằng mũi tên. Mỗi mũi tên đi từ một người đến người có bàn tay trái được nắm.](figs/01-vi.svg)

Bây giờ hãy đứng ở một người bất kỳ và đi theo các mũi tên. Chỉ có tám người, nên sẽ có lúc bạn gặp ai đó lần thứ hai. Ai là người đầu tiên bạn gặp lại? Giả sử đó là một người ở giữa đường. Khi ấy có hai mũi tên cùng đến người này: mũi tên đưa bạn đến lần đầu và mũi tên đưa bạn đến lần này. Nhưng không ai có hai bàn tay trái. Vậy người đầu tiên bạn gặp lại chính là người bạn xuất phát, và đường đi là một vòng kín. Những người ngoài vòng này cũng nắm tay nhau như thế, nên cả cầu tàu chia thành những vòng.

Tất cả dựa vào một điều: mỗi bàn tay trái chỉ có một người nắm được. Giả sử thay vì nắm tay, mỗi người đặt tay lên vai một người khác. Hai người có thể đặt tay lên cùng một vai, và khi ấy vòng tròn mọc thêm cái đuôi.

![Hình 2. Nắm tay trái thì chỉ có vòng. Đặt tay lên vai thì có thể xuất phát từ bên ngoài và không trở về chỗ cũ nữa.](figs/02-vi.svg)

Trong toán học, một vòng như vậy gọi là một **chu trình** của hoán vị. Người ta viết những người trong vòng theo thứ tự gặp được, đặt trong ngoặc: điệu múa của chúng ta là $(1\;4\;3)(2\;7)(5\;8)(6)$. Số cuối trong ngoặc nối trở về số đầu. Vì thế $(1\;4\;3)$, $(4\;3\;1)$ và $(3\;1\;4)$ là cùng một vòng, chỉ khác chỗ bắt đầu. Cho nên Oliver không tìm ra ai đứng đầu. Nhưng $(1\;3\;4)$ là một vòng khác, vì ở đó bác thợ bánh nắm tay bác làm vườn. Cô giáo dạy đàn là một vòng có một người. Cô là một **điểm cố định** của hoán vị, có sách gọi là điểm bất động.

::: {.verse}
**Ai đứng đầu?**

| Lần theo tay nắm bàn tay,
| Cậu tìm xem thử ai đây đứng đầu.
| Chào người làm bánh, đi mau,
| Qua hai người nữa, gặp nhau lại chào.
| Hỏi đầu, hỏi cuối xôn xao,
| Vòng tròn chẳng có người nào đi sau.
| Bảy vòng mỏi cẳng, lắc đầu,
| Cậu ngồi xuống nghỉ, ngó lâu vòng người.
:::

## Mười lăm, hay nhiều hơn?

Trong túi Alice vẫn còn $B_4=15$ của câu chuyện trước. Cô nghĩ rằng có bao nhiêu cách chia bốn người xuống thuyền thì có bấy nhiêu cách chia họ vào các vòng. Rồi cô đếm các bàn tay. Người thứ nhất được chọn một trong $4$ bàn tay trái, người thứ hai chọn trong $3$ bàn tay còn lại, người thứ ba trong $2$, và người cuối nắm bàn tay cuối. Vậy có $4\cdot3\cdot2\cdot1=24$ điệu múa. Chín điệu kia ở đâu ra?

| Cỡ của các vòng | Số cách chia nhóm | Số điệu của mỗi nhóm | Số điệu múa |
|---|---:|---:|---:|
| 4 | 1 | 6 | 6 |
| 3 và 1 | 4 | 2 | 8 |
| 2 và 2 | 3 | 1 | 3 |
| 2, 1 và 1 | 6 | 1 | 6 |
| 1, 1, 1 và 1 | 1 | 1 | 1 |

Thuyền chỉ hỏi có những ai. Vòng múa còn hỏi ai nắm tay ai. Hai người thì chỉ có một cách, ba người thì có hai vòng, bốn người thì có sáu: người số $1$ nắm tay một trong ba người, người này nắm tay một trong hai người còn lại, sau đó không còn gì để chọn. Vẫn bốn người ấy mà có sáu điệu múa, trong khi chỉ có một chuyến thuyền.

![Hình 3. Cả sáu vòng của bốn người múa.](figs/03-vi.svg)

## Một người đến muộn

Có bao nhiêu điệu múa của bốn người gồm đúng hai vòng? Theo bảng là $8+3=11$. Alice muốn tìm quy luật đằng sau con số ấy, và cô để người cuối cùng đến muộn, như cô đã làm với những chiếc thuyền.

Người mới có thể bước vào một vòng đang múa. Người ấy chen vào giữa một người và người mà người này đang nắm tay. Nếu người số $1$ đang nắm tay người số $2$ thì bây giờ số $1$ nắm tay người mới, còn người mới nắm tay số $2$. Đi theo mũi tên, ta gặp người mới ngay sau số $1$, nên ta nói người mới vào **ngay sau** số $1$. Ngay sau mỗi người có một chỗ như thế, nên với ba người thì có ba chỗ. Hoặc người mới múa riêng và tự làm thành một vòng.

![Hình 4. Ba người múa thành các vòng (1 2)(3). Người mới mang số 4 có thể vào ngay sau người số 1, số 2 hoặc số 3. Khi ấy có mũi tên đi từ người này đến người mới.](figs/04-vi.svg)

Ba người có $3$ điệu múa gồm hai vòng và $2$ điệu múa gồm một vòng. Vậy với bốn người và hai vòng, ta có $3\cdot3+2=11$ điệu. Số hoán vị của $n$ thứ có đúng $k$ chu trình được viết là $c(n,k)$ và gọi là **số Stirling loại một**. Nếu người đến muộn rời đi và chỗ hở được nối lại, ta biết ngay trước đó là điệu nào và người ấy đứng ở đâu, nên không sót điệu nào và không điệu nào bị đếm hai lần. Từ đó có

$$c(n,k)=(n-1)\cdot c(n-1,k)+c(n-1,k-1).$$

Hãy so với chuyện đi thuyền. Ở đó người mới chọn một trong $k$ thuyền. Ở đây người mới chọn một trong $n-1$ chỗ, vì ai nắm tay mình là điều quan trọng.

| Số người | 1 vòng | 2 vòng | 3 vòng | 4 vòng | 5 vòng | Mọi điệu múa |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| 2 | 1 | 1 | 0 | 0 | 0 | 2 |
| 3 | 2 | 3 | 1 | 0 | 0 | 6 |
| 4 | 6 | 11 | 6 | 1 | 0 | 24 |
| 5 | 24 | 50 | 35 | 10 | 1 | 120 |

![Hình 5. Số 50 từ đâu ra: bốn lần số 11, cộng với số 6 bên trái nó.](figs/05-vi.svg)

Cộng mỗi hàng lại, ta được $n!=1\cdot2\cdots n$, vì đó là số tất cả các hoán vị.

## Dải lụa cho các vòng

Có thể gói cả một hàng của bảng vào một tích ngắn. Những người múa làm việc ấy bằng dải lụa. Ngày hội, mỗi vòng được phát một dải, có $x$ màu để chọn, và hai vòng có thể cùng màu. Bốn người có bao nhiêu cách múa với dải lụa? Hãy để họ đến lần lượt. Người thứ nhất mở một vòng và có $x$ lựa chọn. Người thứ hai có $x$ màu cho một vòng mới, hoặc $1$ chỗ ngay sau người thứ nhất, tất cả là $x+1$. Người thứ ba có $x+2$, người thứ tư có $x+3$. Mặt khác, một điệu múa có $k$ vòng thì có $x^k$ cách chọn dải lụa. Vậy

$$x(x+1)(x+2)(x+3)=6x+11x^2+6x^3+x^4.$$

Hàng của bốn người đứng ở vế phải. Với hai màu, vế trái là $2\cdot3\cdot4\cdot5=120$ và vế phải là $12+44+48+16=120$. Nhờ tính chất của đa thức mà ta tạm tin ở 8.1, đẳng thức đúng với mọi số $x$, kể cả số âm. Với ba người, nó là $x(x+1)(x+2)=2x+3x^2+x^3$. Hãy thay $x$ bằng $-x$. Vế trái thành $-x(x-1)(x-2)$, vế phải thành $-2x+3x^2-x^3$. Bây giờ đổi dấu tất cả:

$$x(x-1)(x-2)=2x-3x^2+x^3.$$

Vậy các số loại một, với dấu cộng và dấu trừ xen kẽ, viết một giai thừa giảm thành tổng của những lũy thừa. Ở 8.1, các số loại hai làm việc ngược lại.

## Bao giờ mọi người về chỗ cũ?

Mỗi tiếng trống, mọi người cùng bước đến chỗ của người mà mình đang nắm tay. Sau bao nhiêu tiếng trống thì lần đầu tiên ai cũng về đúng chỗ cũ?

| Số tiếng trống | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Bác thợ bánh đứng ở chỗ | 4 | 3 | **1** | 4 | 3 | **1** |
| Bác thợ may đứng ở chỗ | 7 | **2** | 7 | **2** | 7 | **2** |

Vòng ba người về chỗ sau $3,6,9,\dots$ tiếng trống, vòng hai người sau $2,4,6,\dots$ Số đầu tiên hợp với mọi vòng là $6$. Đó là bội chung nhỏ nhất của $3$, $2$, $2$ và $1$, tức là số nhỏ nhất chia hết cho cả bốn số ấy.

Người chơi bài dùng được điều này. Tám lá bài nằm thành một hàng. Hãy chia hàng ấy thành nửa trái và nửa phải, rồi xếp một hàng mới: một lá của nửa trái, một lá của nửa phải, và cứ thế, nửa trái đi trước. Đó là một điệu múa của tám lá bài.

| Chỗ trước khi tráo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Chỗ sau khi tráo | 1 | 3 | 5 | 7 | 2 | 4 | 6 | 8 |

Các vòng của nó là $(1)(2\;3\;5)(4\;7\;6)(8)$, nên sau ba lần tráo, các lá bài nằm lại như cũ. Với $52$ lá thì có thể nhờ máy tính lập bảng. Bảng ấy có hai vòng một lá, một vòng hai lá và sáu vòng tám lá. Vậy sau tám lần tráo thật đều tay, cỗ bài y như chưa ai động đến.

![Hình 6. Tám lá bài được tráo thật đều ba lần. Lá số 2 màu cam đi hết vòng của nó rồi về chỗ.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một bàn tay trái còn trống đến cỗ bài.](figs/07-vi.svg)


::: {.verse}
**Người đến muộn**

| Một người vừa đến muộn,
| Vòng múa dừng đôi giây.
| Chen vào đâu cũng được,
| Mấy người, bấy chỗ đây.
|
| Hoặc một mình một vòng,
| Tay này cầm tay ấy.
| Cộng hai điều lại nhé,
| Hàng dưới hiện ra đấy.
:::

Rồi tiếng trống im, vì một sà lan chở thùng gỗ vừa cập bến và bà lái đò cần chỗ trên cầu tàu. Trong sổ, bà ghi điệu múa là $3+2+2+1$. Bà không ghi ai đã múa với ai. Oliver nhìn sang những chiếc thùng: chúng giống hệt nhau, và cũng phải xếp thành từng hàng. Có bao nhiêu cách xếp tám chiếc thùng, nếu chỉ kể độ dài của các hàng?

## Bí mật toán học

> **Chu trình.** Mỗi hoán vị của một tập hợp hữu hạn tách thành các chu trình, và mỗi phần tử nằm trong đúng một chu trình. Hoán vị quyết định các chu trình của nó. Viết chu trình nào trước, viết từ phần tử nào trong vòng, đều không quan trọng.
>
> **Số Stirling loại một.** $c(n,k)$ là số hoán vị của $n$ phần tử có đúng $k$ chu trình. $c(0,0)=1$, $c(n,0)=0$ với $n\ge1$, và với $n,k\ge1$
> $$c(n,k)=(n-1)\,c(n-1,k)+c(n-1,k-1).$$
>
> **Các tổng.** $c(n,1)+c(n,2)+\dots+c(n,n)=n!$, và
> $$x(x+1)\cdots(x+n-1)=c(n,1)\,x+c(n,2)\,x^2+\dots+c(n,n)\,x^n.$$
>
> **Trở về.** Nếu lặp lại một hoán vị, thì lần đầu tiên mọi phần tử về chỗ cũ là sau một số bước bằng bội chung nhỏ nhất của độ dài các chu trình.

Hãy đọc hệ thức thành lời: phần tử cuối cùng vào ngay sau một trong $n-1$ phần tử kia, hoặc tự nó là một chu trình. $c(0,0)=1$ là cầu tàu không có ai múa. Cần có số ấy thì hàng đầu mới ra đúng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chu trình | Lần theo các bàn tay đến khi về chỗ cũ | Thấy một hoán vị làm gì |
| Điểm cố định | Cô giáo dạy đàn nắm tay của chính mình | Vòng một người cũng là vòng |
| $(1\;4\;3)=(4\;3\;1)$ | Vòng tròn không có đầu | Đếm mỗi vòng một lần |
| Hệ thức cho $c(n,k)$ | Ngay sau mỗi người một chỗ, hoặc một vòng mới | Lập mỗi hàng từ hàng trên |
| Dải lụa | Mỗi vòng có $x$ màu | Đi từ tích sang lũy thừa |
| Bội chung nhỏ nhất | Trống đánh đến khi mọi người về chỗ | Biết khi nào cỗ bài trở lại như cũ |

## Thử nghĩ xem

1. Sáu người nắm tay nhau thế này: $1$ nắm $3$, $2$ nắm $5$, $3$ nắm $6$, $4$ nắm $4$, $5$ nắm $2$, $6$ nắm $1$. Hãy viết ra các vòng. Sau bao nhiêu tiếng trống thì ai cũng về chỗ cũ?
2. Năm người có bao nhiêu cách múa trong một vòng duy nhất? Hãy tìm mà không dùng bảng.
3. Quay ngược tất cả các mũi tên: ai được nắm tay thì bây giờ nắm tay người kia. Các vòng thay đổi ra sao, và số tiếng trống thì sao?

::: {.answers}
**Lời giải.** 1. $(1\;3\;6)(2\;5)(4)$, và ai cũng về chỗ cũ sau $6$ tiếng trống. 2. Người số $1$ nắm tay một trong bốn người, người này nắm tay một trong ba người, và cứ thế: $4\cdot3\cdot2\cdot1=24$. Đó là $c(5,1)$. 3. Các vòng giữ nguyên người và chạy ngược lại, $(1\;4\;3)$ thành $(1\;3\;4)$. Độ dài không đổi, nên số tiếng trống cũng không đổi. Vòng hai người và vòng một người trông vẫn như trước.
:::

## Ghi chú lịch sử

**Những chữ cái quanh vòng tròn.** Tháng Giêng năm 1815, tạp chí *Journal de l'École polytechnique* đăng một bài dài của Augustin-Louis Cauchy về các hoán vị. Trong đó ông viết thứ tự cũ ở trên, thứ tự mới ở dưới, thành hai hàng, như trong bảng của câu chuyện này. Với trường hợp mỗi chữ cái vào chỗ của chữ tiếp theo và chữ cuối vào chỗ của chữ đầu, ông gọi là phép thế vòng quanh, và ông vẽ các chữ cái quanh một vòng tròn. "Phép thế" là từ ông dùng cho cái mà ngày nay ta gọi là hoán vị.

*Nguồn: "Cauchy on Permutations and the Origin of Group Theory", Ex Libris, nonagon.org.*

**Có trước cái tên.** Các số loại một mang tên James Stirling, tác giả một cuốn sách in năm 1730. Nhưng chúng lâu đời hơn. Ở Bảo tàng Anh, Donald Knuth tìm thấy những trang giấy của Thomas Harriot, một người Anh, viết vào khoảng năm 1600 và chưa từng được in. Trong đó có các số này cho đến bảy thứ. Chẳng cần múa cũng gặp các số ấy: cứ khai triển những tích như $x(x+1)(x+2)$ là thấy.

*Nguồn: Donald E. Knuth, "Two notes on notation", American Mathematical Monthly 99, 1992, arXiv:math/9205211.*
