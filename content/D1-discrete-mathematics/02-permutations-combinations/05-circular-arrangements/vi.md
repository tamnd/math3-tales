---
title: Bàn tròn bắt đầu từ đâu?
form: 2
quote: "Họ đứng lên năm lần, ngồi xuống sáu lần. Tôi nấu ăn năm mươi năm nay, chưa nồi canh nào của tôi phải ngồi chờ một phép tính."
by: "Người nấu bếp của tháp tín hiệu"
---

Sáu thuyền trưởng được mời đến tháp tín hiệu ăn tối, và người nào cũng trả lời rằng sẽ đến nếu được ngồi chỗ tốt nhất. Ông Fendrisk nghĩ suốt một đêm. Sáng ra, ông sai khiêng chiếc bàn dài xuống và lăn một chiếc bàn tròn lên cầu thang. Bàn tròn không có đầu bàn, nên chẳng ai ngồi đầu bàn được, và cả sáu người đều nhận lời.

Chỉ còn một việc phải định trước là ai ngồi cạnh ai. Những việc như thế ông Fendrisk không bao giờ phó mặc cho may rủi. Ông đánh số sáu chiếc ghế, gọi các thuyền trưởng là A, B, C, D, E và F, rồi tính: ghế thứ nhất có sáu người để chọn, ghế thứ hai còn năm, cứ thế tiếp tục, được $6!=720$ sơ đồ. Các thuyền trưởng phải ngồi thử hết 720 sơ đồ, xong mới chọn. Ông cho làm trước những sơ đồ dễ thực hiện.

Canh vừa bưng ra thì ông thổi còi. "TẤT CẢ DỜI SANG MỘT GHẾ!" ông hét. Các thuyền trưởng đứng dậy, dời sang ghế bên cạnh rồi lại ngồi xuống. Thuyền trưởng A nhìn sang bên trái, thấy thuyền trưởng B. Ông nhìn sang bên phải, thấy thuyền trưởng F. Trước tiếng còi đã như thế rồi. Sau tiếng còi tiếp theo vẫn như thế, và đến sơ đồ thứ sáu thì canh nguội.

![Hình 1. Sáu sơ đồ đầu tiên của ông Fendrisk. Con số nhỏ là số của ghế, thuyền trưởng A có màu cam. Ai cũng quay mặt vào bàn, nên người bên trái luôn là người kế tiếp theo chiều kim đồng hồ.](figs/01-vi.svg)

::: {.verse}
**Các thuyền trưởng dời ghế**

| Đứng lên, dời ghế một lần,
| Nhìn sang hai phía vẫn gần người quen.
| Bát canh nguội ngắt dưới đèn,
| Ngồi đi ngồi lại, sáu phen một bàn.
:::

## Thế nào là một bữa tiệc?

Alice đếm xem rốt cuộc có gì thay đổi. Ghế nào cũng như ghế nào, con số chỉ nằm trên giấy của ông Fendrisk. Một thuyền trưởng chỉ để ý ai ngồi bên trái mình và ai ngồi bên phải mình. Vậy ta hãy coi hai sơ đồ là cùng một bữa tiệc nếu ở cả hai sơ đồ, mỗi thuyền trưởng có cùng một người bên trái và cùng một người bên phải. Điều đó xảy ra khi xoay sơ đồ này thì thành sơ đồ kia, tức là khi mọi người cùng dời đi một số ghế như nhau. Ngoài ra không còn trường hợp nào khác: một khi đã biết ai ngồi bên trái A, ai ngồi bên trái người ấy, cứ thế đi hết vòng bàn, thì chỉ còn chưa biết A ngồi ghế nào.

Như vậy một bữa tiệc là một vòng gồm sáu thuyền trưởng, còn một sơ đồ là vòng ấy đọc từ ghế số 1. Sách giáo khoa gọi một vòng như thế là một **hoán vị vòng quanh**. Có bao nhiêu sơ đồ cho cùng một vòng? Thuyền trưởng A có thể ngồi vào ghế nào trong sáu ghế cũng được, thế là có sáu sơ đồ. Sáu sơ đồ ấy đều khác nhau, vì mỗi sơ đồ A ngồi một ghế khác. Vòng nào cũng vậy, nên các chồng bằng nhau, và số bữa tiệc là

$$\frac{6!}6=\frac{720}6=120$$

Khi ít khách hơn, vẫn lý lẽ ấy cho những con số nhỏ hơn. Với $n$ khách thì có $n!$ sơ đồ, và mỗi bữa tiệc ứng với $n$ sơ đồ.

| Số khách $n$ | Số sơ đồ $n!$ | Số sơ đồ của một bữa tiệc | Số bữa tiệc |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 1 |
| 3 | 6 | 3 | 2 |
| 4 | 24 | 4 | 6 |
| 5 | 120 | 5 | 24 |
| 6 | 720 | 6 | 120 |

![Hình 2. Tất cả các bữa tiệc với bốn khách. Dưới mỗi bàn là bốn sơ đồ của nó, đọc từ ghế 1, 2, 3 và 4.](figs/02-vi.svg)

Một đội bốn người nằm trong 24 danh sách, từ BANANA hiện ra trong 12 thứ tự của các lá cờ, còn một bữa tiệc ứng với 6 sơ đồ. Lần nào ta cũng dùng một quy tắc. **Quy tắc chia** nói rằng: nếu xếp các danh sách thành chồng sao cho mỗi chồng ứng với một thứ cần đếm và chồng nào cũng có đúng $d$ danh sách, thì số thứ cần đếm bằng số danh sách chia cho $d$.

## Thuyền trưởng A ngồi xuống trước

Oliver đang đói, nên cậu tìm một cách nào xong sớm hơn. Cậu mời thuyền trưởng A ngồi xuống trước, vào ghế nào tùy ý. Ghế nào cũng như ghế nào nên việc ấy không ảnh hưởng gì. Nhưng từ lúc ấy chiếc bàn có chỗ bắt đầu. Ghế thứ nhất là ghế bên trái A, rồi đến ghế thứ hai, thứ ba, thứ tư, và ghế thứ năm là ghế bên phải A.

Ghế thứ nhất có năm thuyền trưởng để chọn, ghế sau còn bốn, rồi ba, hai và một. Vậy có $5!=120$ thứ tự, và thứ tự khác nhau thì bữa tiệc khác nhau, vì tính từ A có ít nhất một ghế đã đổi người.

![Hình 3. Thuyền trưởng A đã ngồi, các ghế khác tính từ ông. Trên mỗi ghế ghi còn mấy người để chọn. A quay mặt vào bàn, nên bên trái của ông là bên phải của hình.](figs/03-vi.svg)

Cách này không đếm thừa gì nên cũng không phải chia. Với $n$ khách, nó cho $(n-1)!$ bữa tiệc, khớp với phép chia ở trên, vì $\frac{n!}n=(n-1)!$.

## Một cặp kính

Thuyền trưởng B và thuyền trưởng C có chung một cặp kính, nên họ muốn ngồi cạnh nhau để còn đọc thực đơn. Trong 120 bữa tiệc, có bao nhiêu bữa như thế?

Hãy coi hai người là một khách, ngồi trên một chiếc ghế dài. Khi ấy có năm khách, và họ ngồi được theo $4!=24$ cách. Trên ghế dài, B có thể ngồi bên trái C hoặc bên phải C, nên mỗi cách trong 24 cách ấy cho hai bữa tiệc. Tất cả là $24\cdot2=48$.

![Hình 4. Hai thuyền trưởng trên một ghế dài, thoạt đầu tính là một khách. Sau đó hai người có hai thứ tự trên ghế. Họ cũng quay mặt vào bàn.](figs/04-vi.svg)

Ở $120-48=72$ bữa tiệc còn lại, hai người không ngồi cạnh nhau. Đếm thẳng 72 bữa này thì mất công hơn là đếm những bữa kia rồi trừ đi.

## Bàn tiệc trong nắp nồi

Canh đựng trong một chiếc nồi bạc, và cái nắp sáng loáng in bóng cả bàn tiệc. Alice nhìn vào nắp nồi mà ngạc nhiên. Trong ấy B ngồi bên phải A, còn F ngồi bên trái A. Mỗi người vẫn có hai người bên cạnh như trước, chỉ khác là đổi bên.

Đó có phải cùng một bữa tiệc không? Còn tùy ta đếm cái gì. Từ đầu đến giờ, trái và phải là hai chuyện khác nhau. Nếu chỉ hỏi ai ngồi cạnh ai, thì một bữa tiệc và ảnh trong gương của nó được tính là một. Khi ấy 120 bữa tiệc nằm thành từng chồng hai bữa, và còn lại 60.

![Hình 5. Một bữa tiệc và ảnh trong gương của nó. Mỗi thuyền trưởng vẫn có hai người bên cạnh như cũ, nhưng trái và phải đổi cho nhau.](figs/05-vi.svg)

Trước khi chia, lại phải hỏi các chồng có bằng nhau không. Có bữa tiệc nào trùng với ảnh trong gương của chính nó không? Nếu có thì người bên trái và người bên phải của mỗi thuyền trưởng phải là một người. Với hai khách thì đúng như vậy, nhưng từ ba khách trở lên thì không thể, vì hai người bên cạnh là hai người khác nhau. Vậy khi không phân biệt trái phải, số bữa tiệc là $\frac{(n-1)!}2$, nhưng chỉ từ $n=3$ trở đi. Trong hình 2, dưới mỗi bàn ở dòng trên là ảnh trong gương của nó, và 6 bữa tiệc còn 3.

## Bốn ngọn đèn trên khay xoay

Trời đã tối. Người nấu bếp đặt lên bàn câu hỏi cuối cùng: một chiếc khay tròn xoay được, trên có bốn ngọn đèn. Mỗi ngọn đèn có chụp kính đỏ hoặc trắng. Nếu bốn chỗ trên khay có đánh số thì có $2^4=16$ kiểu. Nhưng khay xoay được, và hai kiểu mà xoay khay thì trùng nhau chỉ là một vòng đèn. "MƯỜI SÁU CHIA CHO BỐN!" ông Fendrisk hét. "BỐN!"

Alice vẽ ra tất cả rồi xếp lại thành chồng, và cô đếm được sáu chồng.

![Hình 6. Đủ 16 kiểu của bốn ngọn đèn, xếp thành sáu chồng. Các chồng không bằng nhau.](figs/06-vi.svg)

Ông Fendrisk đã quên mất điều kiện của quy tắc chia. Sáu thuyền trưởng là sáu người khác nhau, nên lần xoay nào cũng làm sơ đồ thay đổi. Đèn thì có thể giống nhau. Nếu cả bốn ngọn đều trắng thì xoay thế nào cũng không có gì đổi, và kiểu ấy nằm một mình một chồng. Nếu đỏ và trắng xen kẽ thì chồng có hai kiểu. Trong sáu chồng chỉ có ba chồng đủ bốn kiểu.

Dù vậy vẫn cứu được phép chia. Chồng nhỏ có ít kiểu hơn, nhưng lại có nhiều lần xoay giữ nguyên các kiểu ấy, nên ta đếm cả những lần xoay này. Với mỗi lần xoay, ta hỏi trong 16 kiểu có bao nhiêu kiểu trông vẫn y như trước. Xoay một chỗ thì ngọn đèn nào cũng sang chỗ của ngọn bên cạnh, nên muốn không có gì đổi thì cả bốn ngọn phải giống nhau, và có 2 kiểu như thế. Xoay ba chỗ cũng vậy, vì đó là xoay lùi một chỗ. Xoay hai chỗ thì mỗi ngọn đèn sang chỗ của ngọn đối diện. Vậy hai ngọn đối diện phải giống nhau, và hai cặp đối diện có $2\cdot2=4$ cách chọn màu.

| Xoay | Những đèn phải giống nhau | Số kiểu giữ nguyên |
|---|---|---|
| 0 chỗ | không có | 16 |
| 1 chỗ | cả bốn ngọn | 2 |
| 2 chỗ | hai ngọn đối diện | 4 |
| 3 chỗ | cả bốn ngọn | 2 |

Cứ mỗi kiểu và mỗi lần xoay giữ nguyên kiểu ấy, ta đánh một dấu. Có $16+2+4+2=24$ dấu. Bây giờ xem từng chồng một. Trong chồng có bốn kiểu, mỗi kiểu có một dấu, là dấu của lần xoay 0 chỗ. Trong chồng có hai kiểu, mỗi kiểu có hai dấu. Kiểu nằm một mình thì có bốn dấu. Chồng lớn hay chồng nhỏ cũng đều có bốn dấu, vậy có $\frac{24}4=6$ chồng.

![Hình 7. Mỗi dấu cho biết lần xoay ấy giữ nguyên kiểu đèn. Chồng nào cũng có bốn dấu.](figs/07-vi.svg)

Vòng nào cũng thế chăng? Lấy kiểu đỏ trắng xen kẽ. Khay có $n=4$ chỗ, và phải xoay $d=2$ chỗ thì kiểu này mới trở lại như lúc đầu. Chồng của nó có 2 kiểu, mỗi kiểu có $\frac42=2$ dấu, và $2\cdot2=4$.

Bây giờ cho $n$ và $d$ là những số bất kỳ như thế. Trên đường xoay qua $d$ chỗ, lần nào ta cũng thấy một kiểu khác. Nếu có hai lần giống hệt nhau thì đoạn xoay giữa hai lần ấy đã giữ nguyên kiểu đèn, và kiểu đèn phải trở lại như lúc đầu trước khi đủ $d$ chỗ. Vậy chồng có $d$ kiểu. Từ lúc đầu phải xoay $d$ chỗ thì kiểu đèn mới trở lại, rồi lại phải xoay thêm $d$ chỗ nữa. Vì thế kiểu đèn trở lại sau $d$, $2d$, $3d$ chỗ, cứ thế tiếp tục, còn ở giữa thì không. Sau $n$ chỗ thì cả chiếc khay về vị trí cũ, nên $n$ là bội của $d$, và trong $n$ lần xoay có $\frac nd$ lần giữ nguyên kiểu này. Chồng có $d$ kiểu, mỗi kiểu $\frac nd$ dấu, và $d\cdot\frac nd=n$. Vì vậy cứ lấy số dấu chia cho $n$, dù các chồng không bằng nhau.

## Con đường đã đi

![Hình 8. Từ chiếc bàn tròn đến khay đèn.](figs/08-vi.svg)

Bàn tròn không bắt đầu ở đâu cả. Hoặc ta đếm hết các sơ đồ rồi chia cho số ghế, hoặc ta mời một người ngồi xuống trước và tính từ người ấy. Với những ngọn đèn có thể giống nhau, trước hết ta đếm những kiểu mà mỗi lần xoay giữ nguyên.

Người nấu bếp hâm lại canh, và các thuyền trưởng bắt đầu ăn. Ông Fendrisk ngồi hơi xa bàn, ghi lên những mảnh giấy nhỏ tất cả những gì người ta đã hỏi kể từ buổi sáng có đống cỏ khô: xếp thành dòng, xếp thành vòng, có thứ tự, không có thứ tự, khác nhau hết hay có những thứ giống nhau. Ông có một chiếc tủ mười hai ngăn kéo, và ông thích mỗi thứ nằm trong một ngăn của nó. Có bao nhiêu loại câu hỏi như thế, và mười hai ngăn kéo có đủ không?

## Bí mật toán học

> **Quy tắc chia.** Nếu các danh sách được xếp thành chồng, mỗi chồng ứng với một thứ cần đếm và chồng nào cũng có $d$ danh sách, thì
>
> $$\text{số thứ cần đếm}=\frac{\text{số danh sách}}d$$
>
> **Bàn tròn.** Nếu xoay bàn không làm thay đổi gì thì $n$ người khách khác nhau có $\frac{n!}n=(n-1)!$ cách ngồi. Nếu ảnh trong gương cũng tính là một thì có $\frac{(n-1)!}2$ cách, với $n\ge3$.
>
> **Vòng có những thứ giống nhau.** Các chồng có thể không bằng nhau. Với mỗi lần xoay trong $n$ lần xoay, từ 0 chỗ đến $n-1$ chỗ, hãy đếm số kiểu mà nó giữ nguyên. Cộng $n$ số ấy lại rồi chia cho $n$. Kết quả là số vòng.

*Cách đọc các ký hiệu.* $n$ là số ghế, số khách hoặc số chỗ trên khay, còn $d$ là số danh sách trong một chồng. Lần xoay 0 chỗ giữ nguyên mọi kiểu và cũng được tính.

*Vì sao đúng.* Khi các khách khác nhau, mỗi vòng có $n$ sơ đồ khác nhau, mỗi sơ đồ ứng với một ghế mà người khách thứ nhất có thể ngồi. Khi có những thứ giống nhau, một kiểu có thể có ít hơn. Nhưng kiểu nào nằm trong chồng nhỏ thì được nhiều lần xoay giữ nguyên hơn, và trong chồng nào số dấu cộng lại cũng bằng $n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc chia | Sáu sơ đồ và một nồi canh nguội | Đếm những thứ bị đếm lặp với số lần như nhau |
| Một người ngồi trước | Có thuyền trưởng A, chiếc bàn có chỗ bắt đầu | Cách thứ hai, không cần chia |
| Hai người cạnh nhau | Một ghế dài cho một cặp kính | Những người, sách hay chữ số phải đi liền nhau |
| Ảnh trong gương | Bàn tiệc trong nắp nồi | Vòng cổ, vòng tay lật lại được |
| Kiểu giữ nguyên | Chồng nào cũng bốn dấu | Những vòng có thứ giống nhau |

## Thử nghĩ xem

1. Năm người bạn ngồi quanh bàn tròn, trong đó có hai người muốn ngồi cạnh nhau. Có bao nhiêu cách ngồi?
2. Trong 120 bữa tiệc, có bao nhiêu bữa thuyền trưởng D ngồi đối diện thuyền trưởng A?
3. Một chiếc khay có ba chỗ, mỗi ngọn đèn đỏ hoặc trắng. Vì sao số vòng không thể là $\frac{2^3}3$? Có bao nhiêu vòng?

::: {.answers}
**Lời giải.** 1. Thoạt đầu coi hai người ấy là một khách. Bốn khách có $3!=6$ cách ngồi, hai người ấy có 2 thứ tự, nên có 12 cách. 2. Cho A ngồi xuống trước. Khi ấy D chỉ có một ghế, còn bốn thuyền trưởng kia có $4!=24$ thứ tự. Vậy có 24 bữa trong 120 bữa. 3. $\frac83$ không phải số nguyên. Các chồng không bằng nhau, vì kiểu ba đèn đỏ nằm một mình, kiểu ba đèn trắng cũng vậy. Lần xoay 0 chỗ giữ nguyên 8 kiểu, lần xoay 1 chỗ và lần xoay 2 chỗ mỗi lần giữ nguyên 2 kiểu. Vậy có $\frac{8+2+2}3=4$ vòng: không có đèn đỏ nào, có một, có hai hoặc có ba đèn đỏ.
:::

## Ghi chú lịch sử

**Ký tên thành vòng.** Khi các tên viết dưới nhau trong một lá đơn khiếu nại, thế nào cũng có một tên đứng trước, và người ấy dễ bị coi là kẻ cầm đầu. Tờ "Weekly Journal" tháng 1 năm 1730 kể thủy thủ đã xử trí ra sao. Họ ký tên quanh một vòng tròn, để không ai nhìn giấy mà tìm ra người cầm đầu, và tờ giấy như thế được gọi là "round robin". Vòng tròn không có chỗ thứ nhất, và lần này có người mừng vì điều ấy. Nhiều người kể rằng chữ này bắt nguồn từ một dải ruy băng của Pháp, nhưng không có tài liệu cũ nào làm chứng.

*Nguồn: The Phrase Finder, "Round robin", phrases.org.uk, có dẫn bài trên The Weekly Journal, tháng 1 năm 1730.*

**Một bổ đề mang nhầm tên.** Quy tắc đếm những kiểu giữ nguyên thường được gọi là bổ đề Burnside. Bổ đề là một định lý nhỏ dùng để chứng minh những định lý khác. William Burnside in quy tắc này năm 1897 trong cuốn sách của ông về nhóm (tất cả các lần xoay của một chiếc khay làm thành một nhóm), và viết rõ rằng đó là của Georg Frobenius, người đã công bố từ năm 1887. Vì thế năm 1979 Peter Neumann viết một bài báo nhan đề "A lemma that is not Burnside's", nghĩa là "Một bổ đề không phải của Burnside". Hồi còn là sinh viên ở Cambridge, Burnside từng chuyển sang một trường thành viên (college) khác, và lý do là một chiếc thuyền: ông không đủ giỏi để vào đội chèo thứ nhất của trường cũ, nhưng đủ giỏi cho đội của trường mới.

*Nguồn: MacTutor, "William Burnside"; W. Burnside, Theory of Groups of Finite Order, Cambridge 1897, mục 118 và 119, Project Gutenberg, sách số 40395.*
