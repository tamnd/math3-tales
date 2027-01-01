---
title: Giải thưởng cho viên 14 và 15
form: 2
quote: "Hôm thứ Năm tôi đã xếp được. Rồi có người hắt hơi."
by: "Người đứng thứ chín trong hàng"
---

Ai trong hàng cũng đã suýt làm được. Alice và Oliver lần lượt nghe mười một người kể như vậy trong lúc xếp hàng trước quầy của Edmund & Sons. Một ông khách thậm chí đã làm được trọn vẹn, vào thứ Năm tuần trước, nhưng lúc ấy ông ở một mình và giờ không nhớ mình đã làm thế nào. Để không ai phải đứng cả ngày, người giữ cốc đặt lên quầy cho mỗi người đang chờ một chiếc cốc có ghi số, và những chiếc cốc xếp hàng thay cho họ. Chính ông cũng rút một chiếc, vì ông cũng muốn có giải thưởng. Đó là một chiếc đèn có chao thủy tinh xanh lam, và muốn có đèn thì chỉ cần đẩy hai viên vuông nhỏ về đúng thứ tự.

Thế thì sao chiếc đèn vẫn còn đứng đó?

## Hai viên và một ô trống

Trong một chiếc hộp dẹt có mười lăm viên vuông xếp thành bốn hàng, mỗi hàng bốn chỗ. Một chỗ bỏ trống, là chỗ cuối cùng. Mỗi bước, ta đẩy vào ô trống một viên nằm sát ô ấy, ở bên trái, bên phải, bên trên hoặc bên dưới. Không được nhấc viên nào ra. Viên $14$ và viên $15$ đang đứng nhầm chỗ của nhau, mọi viên khác đều đúng chỗ. Ai đưa được tất cả về đúng thứ tự, với ô trống lại nằm ở góc của mình, thì được chiếc đèn.

![Hình 1. Bên trái là chiếc hộp đang nằm trên quầy. Bên phải là chiếc hộp đúng thứ tự, ai xếp được thì có đèn.](figs/01-vi.svg)

Bạn chơi được trò này ở nhà. Hãy kẻ bốn hàng, mỗi hàng bốn ô, viết các số từ $1$ đến $15$ lên những mẩu giấy, rồi đẩy chúng như đẩy trong hộp. Lần đầu làm quen chỉ cần mười phút.

Đến số của Oliver. Cậu không hề đụng đến hai hàng trên, và sau $16$ bước, viên $14$ đã nằm trước viên $15$. Cả hàng người nín thở. Rồi cậu nhìn lên một hàng. Ở đó viên $12$ nằm trước viên $11$.

![Hình 2. Chiếc hộp của Oliver sau 16 bước. Bây giờ 14 và 15 đã đúng, còn 11 và 12 thì không.](figs/02-vi.svg)

"Hà hơi vào mấy viên ấy đi," một bà khách khuyên, và một người khác biết chắc rằng phải làm từ bên trái mới được. Oliver xếp lại $11$ và $12$ cho đúng, thì $14$ và $15$ lại đổi chỗ như cũ. Cứ như thể chiếc hộp lúc nào cũng để dành một cặp sai. Đây là do vụng về, hay là một quy luật?

## Những cặp đứng ngược

Muốn biết thì cần một con số cho thấy chiếc hộp lộn xộn đến mức nào. Hãy đọc các viên từng hàng một như đọc sách, thành một hàng dài. Rồi xét mọi cặp hai viên. Nếu viên lớn đứng trước viên nhỏ thì đó là một cặp ngược. Trong chiếc hộp trên quầy có đúng một cặp ngược, là $15$ đứng trước $14$. Ô trống cũng được tính, như thể đó là một viên mang số $16$. Trong chiếc hộp đúng thứ tự, ô trống đứng cuối cùng, nên không có gì sai ở đó, và số cặp ngược là $0$.

Một bước làm gì? Ô trống đổi chỗ với một viên. Đó là một phép **đổi chỗ**: hai vật đổi chỗ cho nhau, mọi vật khác đứng yên. Nếu ô trống đi ngang, hai vật ấy đứng cạnh nhau trong hàng dài. Nếu ô trống đi lên hoặc đi xuống, giữa chúng có ba viên khác. Vậy ta phải biết một phép đổi chỗ làm gì với số cặp ngược, kể cả khi hai vật đứng xa nhau.

Lúc này những chiếc cốc trên quầy giúp được việc, chính là những chiếc cốc ghi số đang giữ chỗ cho mọi người. Sáu chiếc trong số đó đứng theo thứ tự $2;5;3;6;1;4$, vì có người chen hàng. Các cặp ngược là $2$ và $1$, $5$ và $3$, $5$ và $1$, $5$ và $4$, $3$ và $1$, $6$ và $1$, $6$ và $4$, tất cả là $7$ cặp. Bây giờ cốc $5$ và cốc $1$ cần đổi chỗ. Hãy cho chúng đi bộ, sao cho lần nào cũng chỉ có hai chiếc đứng cạnh nhau vượt qua nhau.

![Hình 3. Cốc 5 đi đến chỗ của cốc 1, rồi cốc 1 đi ngược lại. Bên phải là số cặp ngược trong mỗi hàng.](figs/03-vi.svg)

Khi hai chiếc đứng cạnh nhau vượt qua nhau, chỉ riêng cặp ấy thay đổi, vì với mọi chiếc khác, hai chiếc ấy vẫn ở phía cũ. Vậy số cặp ngược tăng $1$ hoặc giảm $1$, và đổi từ lẻ sang chẵn hoặc từ chẵn sang lẻ. Cốc $5$ cần ba bước như thế. Cốc $1$ đi ngược lại chỉ cần hai, vì cốc $5$ đã vượt qua cốc $1$ rồi. Cộng lại là năm lần đổi, và sau năm lần đổi, lẻ đã thành chẵn. Với mọi khoảng cách đều như vậy:

| Số vật ở giữa | Số bước đi | Số bước về | Cộng lại |
|---:|---:|---:|---:|
| $0$ | $1$ | $0$ | $1$ |
| $1$ | $2$ | $1$ | $3$ |
| $2$ | $3$ | $2$ | $5$ |
| $3$ | $4$ | $3$ | $7$ |

Đường đi luôn dài hơn đường về một bước. Vì thế tổng luôn lẻ. Mỗi phép đổi chỗ, gần hay xa, đều biến số cặp ngược từ chẵn thành lẻ và từ lẻ thành chẵn.

## Ô trống về nhà

Bây giờ chỉ cần theo dõi ô trống. Ô trống bắt đầu ở góc của mình, đi dạo một vòng, và cuối cùng phải về lại góc ấy. Mỗi bước sang trái phải có một bước sang phải, mỗi bước lên phải có một bước xuống. Vậy khi về đến nhà, ô trống đã đi một số chẵn bước.

![Hình 4. Một lần đi dạo của ô trống. Mỗi bước đi từ ô trắng sang ô xám hoặc ngược lại, nên chỉ sau một số chẵn bước, ô trống mới có thể về đến nhà.](figs/04-vi.svg)

Ta ghép hai điều ấy lại. Chiếc hộp bắt đầu với một cặp ngược.

| Số bước đã đi | Số cặp ngược | Ô trống có thể ở nhà không? |
|---|---|---|
| $0$ | $1$, lẻ | có |
| $1;3;5;\dots$ | chẵn | không |
| $2;4;6;\dots$ | lẻ | có |

Cứ khi nào ô trống ở nhà, số cặp ngược là số lẻ. Nhưng chiếc hộp đúng thứ tự có $0$ cặp ngược, mà $0$ là số chẵn. Vậy không ai lấy được chiếc đèn, dù kiên nhẫn đến đâu, dù làm từ bên trái. Một điều mà không bước đi nào thay đổi được như thế gọi là một **bất biến**. Ở đây, bất biến nối hai con số với nhau. Số thứ nhất là số cặp ngược. Số thứ hai cho biết ô trống đang cách nhà mấy bước. Khoảng cách này lẻ sau một số lẻ bước và chẵn sau một số chẵn bước, vì mỗi bước đi từ ô trắng sang ô xám hoặc ngược lại. Vậy trong hai con số ấy lúc nào cũng có một số lẻ và một số chẵn.

::: {.verse}
**Ô trống đi dạo**

| Có ô trống dạo quanh nhà,
| Lên bao nhiêu bước ắt là xuống thôi.
| Sang ngang mấy bước dạo chơi,
| Về nhà, số bước chẵn rồi, tất nhiên.
| Mỗi lần đổi chỗ hai viên,
| Lẻ liền thành chẵn, chẵn liền lẻ ngay.
| Chẵn lần đổi chỗ về đây,
| Số đôi ngược lẻ, giờ này lẻ nguyên.
:::

## Nếu có hai cặp sai thì sao?

Alice muốn giúp ông khách hôm thứ Năm. Biết đâu chiếc hộp của ông hơi khác một chút. Giả sử $1$ và $2$ cũng đã đổi chỗ cho nhau. Khi ấy có hai cặp ngược, và hai là số chẵn. Con số của ta không còn phản đối gì nữa.

![Hình 5. Ở đây 1 và 2 cũng đổi chỗ. Hai cặp ngược là một số chẵn, và bất biến không cấm điều gì.](figs/05-vi.svg)

Nhưng như thế đã có đường đi chưa? Con số ấy không trả lời được, vì chỉ cho biết điều gì bị cấm. Muốn chắc là làm được thì phải có người chỉ ra cách đẩy, và việc ấy đã có người làm: mọi chiếc hộp với ô trống ở nhà và số cặp ngược chẵn đều xếp lại được. Ở đây ta tin điều đó mà chưa chứng minh, vì chứng minh ấy khá dài, và phần ghi chú lịch sử cho biết ai đã tìm ra. Với những chiếc hộp nhỏ thì có thể xét hết mọi trạng thái, và có người đã xét.

| Chiếc hộp | Tất cả các trạng thái | Đến được từ hộp đúng thứ tự |
|---|---:|---:|
| $2$ hàng, mỗi hàng $2$ ô, ba viên | $24$ | $12$ |
| $2$ hàng, mỗi hàng $3$ ô, năm viên | $720$ | $360$ |
| $3$ hàng, mỗi hàng $3$ ô, tám viên | $362\,880$ | $181\,440$ |

Lần nào cũng đúng một nửa, và trong nửa kia không bao giờ có $0$ cặp ngược. Với chiếc hộp nhỏ nhất, ta nhìn thấy được điều ấy bằng mắt. Ở đó ô trống chỉ có thể đi vòng quanh, và mỗi nửa là một vòng mười hai trạng thái.

![Hình 6. Tất cả 24 trạng thái của chiếc hộp nhỏ nhất, xếp thành hai vòng. Mỗi bước dẫn đến trạng thái bên cạnh trong cùng vòng, và không bước nào dẫn sang vòng kia.](figs/06-vi.svg)

Làm sao nhận ra những bài toán như vậy? Mỗi nước đi đổi chỗ hai vật, và đích đến là một thứ tự. Khi ấy hãy đếm số nước đi và số cặp ngược. Cách này cũng giúp được với những chiếc cốc. Chúng đứng theo thứ tự $2;5;3;6;1;4$, có $7$ cặp ngược, và có người muốn xếp lại cho đúng bằng đúng mười lần đổi chỗ hai chiếc bất kỳ. Người ấy khỏi cần mất công: sau mười lần đổi chỗ, con số vẫn lẻ. Một lần thì không đủ, nhưng ba lần thì làm được, và vì thế năm lần, bảy lần hay mọi số lẻ lớn hơn cũng được.

## Con đường đã đi

Alice viết lý do lên một tấm thẻ, và anh bán hàng trẻ đọc đi đọc lại hai lần. Lúc đầu mặt anh tái đi, rồi anh nhẹ cả người, vì quầy chỉ có mỗi chiếc đèn ấy, mà lại là đèn đi mượn. Anh đặt tấm thẻ bên cạnh chiếc hộp. Hàng người vẫn đứng nguyên. Dẫu sao thì ai trong hàng cũng đã suýt làm được.

![Hình 7. Từ một cặp ngược đến chiếc hộp có hai nửa không bao giờ gặp nhau.](figs/07-vi.svg)

Người giữ cốc thu những chiếc cốc về, vì trời đã tối. Sau quầy là cánh cửa lớn dẫn ra khỏi tòa nhà trên cầu tàu, và phía trên cửa treo một dãy mười hai ngọn đèn, lần này không có ngọn nào là đèn đi mượn. Mười một ngọn đang sáng. Oliver đếm hai lần, rồi cậu nhìn thấy những cái cần gạt.

## Bí mật toán học

> **Mỗi phép đổi chỗ hai vật trong một hàng làm số cặp ngược tăng hoặc giảm một số lẻ. Vì vậy, nếu muốn xếp đúng thứ tự bằng một số chẵn lần đổi chỗ, thì số cặp ngược lúc đầu phải là số chẵn.**

Một cách xếp các vật thành hàng gọi là một hoán vị, và một cặp ngược gọi là một nghịch thế. Gọi $I$ là số nghịch thế và $s$ là số lần đổi chỗ đã làm. Nếu lúc đầu có $I_0$ nghịch thế thì lúc nào cũng có

$$
I\equiv I_0+s\pmod 2
$$

Ta đọc như sau: $I$ và $I_0+s$ cùng chẵn hoặc cùng lẻ. Với chiếc hộp trên quầy, $I_0=1$, và $s$ chẵn khi ô trống ở nhà. Vậy $I$ lẻ, và $I=0$ là không thể. Khi có $k$ vật ở giữa, số bước của một phép đổi chỗ là

$$
(k+1)+k=2k+1
$$

và số này lẻ với mọi $k$, kể cả $k=0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cặp ngược | Số $5$ đứng trước số $3$ | Nói bằng một con số rằng một hàng lộn xộn đến đâu |
| Mỗi phép đổi chỗ là lẻ | Đi ba bước, về hai bước | Theo dõi chẵn lẻ qua từng nước đi |
| Ô trống mang số $16$ | Một viên không ai nhìn thấy | Coi mỗi bước là một phép đổi chỗ |
| Ô trống về nhà | Ô trắng, ô xám | Biết rằng số bước là số chẵn |
| Hai nửa | Hai vòng, mỗi vòng mười hai trạng thái | Thấy rằng có thứ tự mãi mãi không đến được |

## Thử nghĩ xem

1. Có người xếp các viên theo thứ tự ngược: $15;14;13$, cứ thế xuống đến $1$, và ô trống ở cuối. Chiếc hộp này có xếp lại cho đúng được không?
2. Bốn chiếc cốc đứng theo thứ tự $2;3;4;1$. Cần ít nhất mấy lần đổi chỗ để xếp lại đúng? Có thể làm bằng đúng bốn lần, hay đúng năm lần không?
3. Với chiếc hộp trên quầy, có người đề nghị một đích khác. Ô trống phải ở chỗ đầu tiên, góc trên bên trái, và sau đó là $1;2;3$ cho đến $15$. Con số của ta có cấm điều đó không?

::: {.answers}
**Lời giải.**

1. Cặp nào cũng ngược, và có $\frac{15\cdot14}2=105$ cặp. Đó là số lẻ, mà ô trống ở nhà. Vậy không xếp lại được.
2. Các cặp ngược là $2$ và $1$, $3$ và $1$, $4$ và $1$, tất cả là ba. Ba lần là đủ: đổi chỗ $1$ với $4$, rồi với $3$, rồi với $2$. Một lần thì không đủ, vì không chiếc cốc nào đứng đúng chỗ mà một lần chỉ dời được hai chiếc. Hai và bốn là số chẵn nên không bao giờ hợp. Năm lần thì được: đổi chỗ hai chiếc bất kỳ, đổi lại như cũ, rồi làm ba lần kia.
3. Không. Ô trống cách nhà $3$ cột và $3$ hàng, nên đã đi một số chẵn bước, và số cặp ngược vẫn phải lẻ. Ở đích, số $16$ đứng trước cả $15$ viên, tạo ra $15$ cặp ngược, một số lẻ. Vậy không có gì bị cấm. Theo nửa định lý mà ta đã tin khi chưa chứng minh, điều này thật sự làm được.
:::

## Ghi chú lịch sử

**Hai nửa của một bài báo.** Năm 1879, tạp chí *American Journal of Mathematics* đăng hai bài viết về chiếc hộp mười lăm viên. Trong bài thứ nhất, W. W. Johnson giải thích vì sao những trạng thái lẻ không xếp lại được. Trong bài thứ hai, W. E. Story chứng minh rằng mọi trạng thái chẵn đều xếp lại được. Ban biên tập viết thêm một lời phân trần vì đã bàn đến một trò chơi: mấy tuần liền công chúng Mỹ chỉ nói về trò ấy, và cứ mười người thì chín người bị cuốn vào, đủ cả nam nữ, mọi lứa tuổi và mọi cảnh ngộ. Như vậy bài thứ nhất nói về một nửa số trạng thái, còn bài thứ hai nói về nửa kia.

**Ai đã nghĩ ra trò này?** Suốt một thời gian dài, người ta tin rằng đó là sáng tạo của Sam Loyd, người kể về giải thưởng một nghìn đô la cho viên $14$ và $15$. Năm 1891 ông lần đầu nhận trò chơi là của mình. Nghiên cứu về sau cho thấy ông không phải người nghĩ ra. Chính Noyes Chapman, trưởng bưu điện ở Canastota thuộc bang New York, đã nộp đơn xin bằng sáng chế vào tháng 3 năm 1880, và đến tháng 7 năm ấy thì cơn sốt đã qua. Một nghìn đô la của Loyd chưa bao giờ gặp nguy hiểm.

*Nguồn: Aaron F. Archer, "A Modern Treatment of the 15 Puzzle", American Mathematical Monthly, 1999; Eric W. Weisstein, "15 Puzzle", MathWorld.*
