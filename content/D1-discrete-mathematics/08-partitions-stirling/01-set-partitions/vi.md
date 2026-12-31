---
title: Người mới ngồi ghép, hay lấy thuyền mới
form: 2
quote: "Thuyền nào tôi cũng sơn cùng một ngày, cùng một cái chổi, để không chiếc nào lên mặt với chiếc nào."
by: "Bà lái đò, tính tiền theo chuyến"
---

Bà lái đò bán một loại vé dài kỳ có thời hạn rất lạ: vé dùng được cho đến khi khách hết chuyện để nói với nhau. Vé dành cho những nhóm sáng nào cũng cùng sang bên kia cảng. Trên vé ghi nhóm đi mấy chiếc thuyền. Mỗi sáng cả nhóm chia nhau xuống thuyền theo một cách chưa dùng lần nào, để không ai phải nghe lại chuyện cũ. Khi không còn cách nào mới thì vé hết hạn. Mỗi chuyến giá một đồng xu, và phải trả trước.

Rắc rối nằm ở hai chữ "trả trước". Một sáng đầu tuần, bác thợ bánh, bác thợ may, bác làm vườn và cô đưa thư ra bến hỏi mua vé hai thuyền. Bà lái đò đưa cho họ bốn chiếc áo phao đánh số từ $1$ đến $4$, theo đúng thứ tự ấy. Cậu bé Oliver, vốn nhanh nhảu, tính tiền giúp. Mỗi người trong bốn người xuống thuyền bên trái hoặc thuyền bên phải, vậy $2\cdot2\cdot2\cdot2$ là $16$ đồng. Họ trả đủ. Đến buổi sáng thứ tám, bốn người đứng trên bến tới trưa mà không tìm ra cách ngồi nào mới. Thế là họ đòi lại chín đồng.

Oliver đã đếm cái gì?

## Khi nào hai chuyến là một?

Nội quy của bến được viết bằng sơn trên một tấm bảng. Ai cũng phải đi. Không thuyền nào rời bến mà trống không. Mỗi thuyền chở được bao nhiêu người cũng xong. Các thuyền trông giống hệt nhau và không có tên, còn ai ngồi ghế nào thì không quan trọng. Vì thế, muốn tả trọn một chuyến, chỉ cần nói ai đi cùng ai.

![Hình 1. Bà lái đò, tấm bảng nội quy, và chuyến mà bác thợ bánh đi với bác làm vườn, bác thợ may đi với cô đưa thư.](figs/01-vi.svg)

Một cách chia như thế gọi là một **phân hoạch** của tập hợp những người ấy: mỗi người ở trong đúng một nhóm, và không nhóm nào rỗng. Mỗi nhóm gọi là một **khối**. Chữ "khối" ở đây không nói về hình khối hay sức nặng, nó chỉ có nghĩa là những người ngồi chung. Để viết cho gọn, ta kẻ một vạch giữa các khối: $13\mid24$ là bác thợ bánh ngồi với bác làm vườn, bác thợ may ngồi với cô đưa thư. $24\mid13$ và $31\mid42$ vẫn là phân hoạch ấy, vì chẳng ai đổi bạn đồng hành.

Giờ thì có thể liệt kê các chuyến của bốn người khách mà không sót. Hoặc có một người ngồi riêng, hoặc mỗi thuyền hai người, và khi đó số $1$ có một trong ba người bạn.

| Ai đi với ai | Các chuyến | Số chuyến |
|---|---|---:|
| Một người ngồi riêng | $1\mid234$, $2\mid134$, $3\mid124$, $4\mid123$ | 4 |
| Hai và hai | $12\mid34$, $13\mid24$, $14\mid23$ | 3 |

![Hình 2. Tất cả bảy chuyến của bốn người trên hai thuyền.](figs/02-vi.svg)

Bốn người khách nói đúng. Oliver đã đếm như thể thuyền có bên trái, bên phải. Trong $16$ câu trả lời của cậu, có hai câu dồn tất cả vào một thuyền, còn thuyền kia trống, mà thế là trái nội quy. $14$ câu còn lại đi thành từng cặp. Nếu mọi người cùng đổi từ trái sang phải và từ phải sang trái, câu trả lời khác đi mà ai vẫn ngồi với người ấy. Vậy còn lại $(16-2)/2=7$ chuyến.

![Hình 3. Mười sáu câu trả lời của Oliver. Mỗi cặp màu cam là một chuyến, hai câu màu xám có một thuyền trống.](figs/03-vi.svg)

::: {.verse}
**Tấm vé hai thuyền**

| Vé ghi hai chiếc thuyền thôi,
| Sáng nào cũng đổi người ngồi với ta.
| Bảy hôm chuyện lạ kể ra,
| Đến hôm thứ tám cả nhà đứng im.
| Đổi thuyền trái phải đi tìm,
| Vẫn từng ấy bạn im lìm nhìn nhau.
| Khách rằng: "Bỏ trống thuyền đầu!"
| Bà rằng: "Thuyền trống đi đâu? Cấm rồi."
:::

## Chiếc áo phao thứ năm

Nhóm sau có thêm người thứ năm, bác thợ đồng hồ, và hỏi mua vé ba thuyền. Lại viết ra một danh sách cũng được, nhưng danh sách càng dài thì càng dễ sót. Alice, bạn của Oliver, muốn có con số mà không cần danh sách. Bác thợ đồng hồ mặc áo số $5$, và cô để bác đợi trên bến cho đến khi bốn người kia đã yên chỗ. Sau đó chỉ có thể xảy ra hai chuyện.

**Bác ngồi ghép với người khác.** Khi ấy bốn người kia đã ngồi trên ba thuyền. Không thuyền nào trống, nên mỗi thuyền có một người, và người thứ tư ngồi cạnh một trong ba người ấy. Vậy có đúng hai người ngồi chung, và có $6$ đôi như thế: $12$, $13$, $14$, $23$, $24$ và $34$. Lần nào bác cũng được chọn một trong ba thuyền. Thuyền không có tên, nhưng giờ bác phân biệt được nhờ người ngồi bên trong. Cả thảy là $3\cdot6=18$ chuyến.

**Bác lấy một thuyền mới.** Khi ấy bốn người kia chỉ ngồi trên hai thuyền, và ta đã biết có $7$ cách. Bác chẳng phải chọn gì, vì thuyền trống nào cũng giống thuyền nào. Như vậy có $7$ chuyến, và tất cả là $18+7=25$.

![Hình 4. Bác thợ đồng hồ đến sau cùng. Bác ngồi ghép vào một trong ba thuyền, hoặc lấy một thuyền mới.](figs/04-vi.svg)

Có sót chuyến nào không, có chuyến nào bị đếm hai lần không? Hãy lấy một chuyến bất kỳ của năm người rồi mời bác thợ đồng hồ lên bờ. Nếu bác ngồi riêng, thuyền của bác được trả lại bến, và còn hai thuyền. Nếu bác ngồi chung, vẫn còn ba thuyền, và ta còn nhìn ra thuyền nào vừa có bác. Vậy mỗi chuyến của năm người đến từ đúng một chuyến của bốn người và đúng một lần chọn. Lý lẽ này không cần đến số $5$ hay số $3$. Nó đúng với mọi người khách cuối cùng và mọi số thuyền.

Số phân hoạch của $n$ thứ thành $k$ khối được viết là $S(n,k)$, đọc là "S của n và k". Đó là **số Stirling loại hai**. Cũng có loại một, còn đợi những vòng múa ở 8.3. Lý lẽ trên bây giờ được viết thành một **hệ thức truy hồi**, tức là quy tắc tính một số từ những số đã có trước nó:

$$S(n,k)=k\cdot S(n-1,k)+S(n-1,k-1).$$

Người mới ngồi ghép vào một trong $k$ thuyền, hoặc lấy một thuyền mới. Để bắt đầu, ta cần các ô ở rìa bảng. Một thuyền thì có một cách: tất cả cùng xuống. Bao nhiêu người bấy nhiêu thuyền thì mỗi người một thuyền, cũng là một cách. Thuyền nhiều hơn người thì không có cách nào. Còn nếu chẳng ai đến và chẳng cần thuyền nào, cũng có một cách: cứ để bến yên như thế. Vậy $S(0,0)=1$. Từ đó, mỗi hàng của bảng được tính ra từ hàng trên.

| Số người | 1 thuyền | 2 thuyền | 3 thuyền | 4 thuyền | 5 thuyền | 6 thuyền |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3 | 1 | 3 | 1 | 0 | 0 | 0 |
| 4 | 1 | 7 | 6 | 1 | 0 | 0 |
| 5 | 1 | 15 | 25 | 10 | 1 | 0 |
| 6 | 1 | 31 | 90 | 65 | 15 | 1 |

![Hình 5. Số 90 từ đâu ra: ba lần số ngay trên nó, cộng với số nằm bên trái số ấy.](figs/05-vi.svg)

Vậy vé cho sáu người và ba thuyền giá $3\cdot25+15=90$ đồng, và không ai phải ngồi viết ra chín mươi chuyến.

## Hai lối tắt và một hộp sơn

Với hai thuyền thì không cần đến bảng. Số $1$ ngồi xuống trước. Rồi mỗi người còn lại trả lời một câu hỏi: có xuống cùng thuyền ấy không? Với bốn người, ta được $2\cdot2\cdot2=8$ dãy câu trả lời, trong đó có một dãy mà ai cũng nói có, và thuyền thứ hai trống không. Vậy $S(4,2)=2^3-1=7$, và nói chung $S(n,2)=2^{n-1}-1$. Còn nếu số thuyền chỉ kém số người một chiếc thì có đúng một đôi ngồi chung, và ta chỉ phải chọn đôi ấy: $S(n,n-1)=\binom n2$. Ký hiệu này ở chương 2 là số cách chọn $2$ người trong $n$ người, và với sáu người nó là $15$.

Thế nếu bà lái đò sơn cho mỗi thuyền một cái tên? Khi ấy ba khối của mỗi phân hoạch có thể xuống ba thuyền có tên theo $3\cdot2\cdot1=6$ cách, và sáu cách này khác nhau, vì không thuyền nào trống. Vậy $90$ trở thành $540$. Chương 5 đã tìm những số như thế bằng cách thêm vào rồi bớt ra. Sáu người có $3^6=729$ câu trả lời. Hãy chọn một trong ba thuyền để trống, còn sáu người tùy ý xuống hai thuyền kia: có $3\cdot2^6=192$ câu như vậy, và phải bớt đi. Nhưng nếu tất cả cùng xuống thuyền thứ nhất thì thuyền thứ hai trống, thuyền thứ ba cũng trống, nên câu ấy đã bị bớt hai lần. Với hai thuyền kia cũng thế, vậy phải trả lại $3$ câu. Ta được $729-192+3=540$, và hai chương nói cùng một con số.

Còn nếu Oliver chia ngay $16$ cho $2$ thì sao? Số $8$ ấy đúng với một bến cho phép một thuyền trống: nó đếm bảy chuyến kia và thêm chuyến mà cả nhóm ngồi chung một thuyền. Bến này cấm thuyền trống, nên Oliver phải bỏ hai câu có thuyền trống trước đã, rồi mới được chia.

## Ba người khách và bốn bến

Không bán vé thì những điều này dùng để làm gì? Để tách một lũy thừa ra thành từng phần. Bên kia cảng có bốn bến, và bến nào cũng có tên. Ba người khách, mỗi người nói mình muốn lên bến nào. Có $4\cdot4\cdot4=64$ câu trả lời.

Bây giờ hãy đếm chính $64$ câu ấy theo cách khác. Những ai muốn lên cùng một bến thì đi chung thuyền, và các thuyền khác nhau đến những bến khác nhau.

| Số thuyền | Số phân hoạch của ba người | Chọn bến cho các thuyền | Số câu trả lời |
|---:|---:|---:|---:|
| 1 | 1 | 4 | 4 |
| 2 | 3 | $4\cdot3$ | 36 |
| 3 | 1 | $4\cdot3\cdot2$ | 24 |

![Hình 6. 64 câu trả lời, xếp theo số thuyền.](figs/06-vi.svg)

Có bao nhiêu bến thì bảng vẫn lập như thế, nên với $x$ bến ta được

$$x^3=x+3\,x(x-1)+x(x-1)(x-2).$$

Một tích mà thừa số sau kém thừa số trước một đơn vị gọi là giai thừa giảm. Ta đã gặp nó ở chương 2. Với $n$ người khách, phần ứng với $k$ thuyền là $S(n,k)$ nhân với giai thừa giảm có $k$ thừa số. Cộng những phần như thế dễ hơn cộng lũy thừa. Chẳng hạn các tích $1\cdot0$, $2\cdot1$, $3\cdot2$, $4\cdot3$ cộng lại được $20$, đúng bằng một phần ba của tích kế tiếp $5\cdot4\cdot3$.

Công thức vẫn đúng khi $x$ không phải là số bến, như $x=\frac12$. Hai vế đều là đa thức, tức là tổng của các lũy thừa của $x$ có nhân thêm những con số. Hai đa thức bằng nhau ở mọi $x=0,1,2,3,\dots$ thì bằng nhau ở khắp nơi. Ta tạm tin điều này. Lý do của nó thuộc về môn đại số.

## Con đường đã đi

![Hình 7. Từ tấm vé dài kỳ đến các lũy thừa.](figs/07-vi.svg)

Từ hàng này sang hàng sau của bảng, ta chỉ phải hỏi người khách cuối cùng.

::: {.verse}
**Thêm một người**

| Thêm một người chạy tới,
| Có hai lẽ mà thôi:
| Ghé vào thuyền có khách,
| Mấy thuyền, mấy cách ngồi;
|
| Hoặc lấy thuyền còn trống,
| Một cách, chẳng chung đôi.
| Cộng hai bên làm một,
| Hàng mới đã xong rồi.
:::

Trên chuyến thuyền cuối cùng về nhà, các vị khách cất tiếng hát. Bài hát có bốn câu, và Alice, vốn hay để ý chỗ kết, lắng nghe chữ cuối của từng câu. Câu thứ hai vần với câu thứ tư. Bốn câu hát còn có thể vần với nhau theo bao nhiêu cách khác, và có phải hát hết từng cách mới biết không?

## Bí mật toán học

> **Phân hoạch của tập hợp.** Một phân hoạch của một tập hợp là một cách chia nó thành các khối. Không khối nào rỗng, và mỗi phần tử nằm trong đúng một khối. Thứ tự của các khối không được tính.
>
> **Số Stirling loại hai.** $S(n,k)$ là số phân hoạch của một tập hợp có $n$ phần tử thành $k$ khối. $S(0,0)=1$, và $S(n,0)=S(0,k)=0$ với $n,k\ge1$. Với $n,k\ge1$ ta còn có hệ thức
> $$S(n,k)=k\,S(n-1,k)+S(n-1,k-1).$$
>
> **Hai cột.** Với $n\ge2$: $S(n,2)=2^{n-1}-1$ và $S(n,n-1)=\binom n2$.
>
> **Lũy thừa.** Với mỗi số $x$ và mỗi $n\ge1$, lũy thừa $x^n$ là tổng của các tích
> $$S(n,k)\cdot x(x-1)\cdots(x-k+1)\qquad\text{với }k=1,2,\dots,n.$$

Hãy đọc hệ thức thành lời: phần tử cuối cùng vào một trong $k$ khối của những phần tử kia, hoặc tự nó làm thành một khối. Ở dòng cuối, tích có $k$ thừa số. Với $k=1$, tích ấy chỉ là $x$. Số cách xếp vào $k$ hộp có tên mà không hộp nào rỗng là $k!\,S(n,k)$, trong đó $k!=1\cdot2\cdots k$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân hoạch của tập hợp | Ai đi với ai, trên những thuyền không tên | Nói cho đúng mình đang đếm gì |
| Có tên hay không | Bảy chuyến, mười sáu câu trả lời | Tìm xem vì sao đếm thừa |
| Hệ thức cho $S(n,k)$ | Người cuối ngồi ghép, hay lấy thuyền mới | Lập mỗi hàng từ hàng trên |
| $S(0,0)=1$ | Chẳng ai đến, cứ để bến yên | Có chỗ để bắt đầu bảng |
| Hai khối | "Có ngồi với số 1 không?" | Ra con số mà không cần bảng |
| Lũy thừa từ giai thừa giảm | Ba người khách, bốn bến | Tách lũy thừa thành những phần dễ hơn |

## Thử nghĩ xem

1. Hãy viết ra tất cả phân hoạch của bốn người khách thành ba khối. Như vậy bạn đã kiểm tra số nào trong bảng?
2. Vé cho bảy người và ba thuyền giá bao nhiêu?
3. Tám đứa trẻ xuống hai thuyền không tên, không thuyền nào trống. Có người nói: $2^8=256$, một nửa là $128$. Bảng lại nói $127$. Đã thiếu ai, hay thừa ai?

::: {.answers}
**Lời giải.** 1. $12\mid3\mid4$, $13\mid2\mid4$, $14\mid2\mid3$, $23\mid1\mid4$, $24\mid1\mid3$, $34\mid1\mid2$. Có sáu phân hoạch, và $S(4,3)=6$. 2. $S(7,3)=3\cdot S(6,3)+S(6,2)=3\cdot90+31=301$ đồng. 3. Trong $256$ câu trả lời có cả hai câu dồn hết vào một thuyền, mà thuyền trống thì không được phép. Phải bỏ hai câu ấy đi trước: $(256-2)/2=127$. Lấy ngay một nửa của tất cả thì đếm cả chuyến mà tám đứa trẻ ngồi chung một thuyền.
:::

## Ghi chú lịch sử

**Một bảng số thời Edo.** Năm 1782 ở Nhật Bản, Masanobu Saka đưa ra hệ thức của câu chuyện này trong tác phẩm *Sanpō-Gakkai*. Ông dùng nó để tính các số cho đến mười một thứ. Còn các số ấy thì trước ông đã có người tìm ra. Chúng nằm trong cuốn *Methodus Differentialis* mà James Stirling in năm 1730. Với Stirling, chúng chẳng dính dáng gì đến các nhóm. Ông viết lũy thừa qua giai thừa giảm vì muốn tính tổng của những chuỗi vô hạn cho nhanh hơn, và ông không dùng hệ thức mà về sau Saka mới đưa ra.

*Nguồn: Toufik Mansour và Matthias Schork, "Commutation Relations, Normal Ordering, and Stirling Numbers", CRC Press, 2016, chương 1.*

**Một cái tên và một thị trấn nhỏ.** Người đầu tiên gọi chúng là số Stirling là Niels Nielsen, năm 1904, và ông kể rằng T. N. Thiele đã gợi ý cho ông cái tên ấy. Có tên rồi vẫn có người tìm ra lần nữa. Đầu những năm 1930, Hansraj Gupta làm việc ở một thị trấn nhỏ, xa trường đại học duy nhất của vùng Panjab thời ấy. Ông tự mình tìm lại các số Stirling và viết về chúng trong luận án tiến sĩ.

*Nguồn: Donald E. Knuth, "Two notes on notation", American Mathematical Monthly 99, 1992, arXiv:math/9205211.*
