---
title: Bảy đường thẳng qua số 0
form: 2
quote: "Con số treo ở đó bao nhiêu năm nay, mà chưa một ai hỏi tôi đó là số của cái gì."
by: "Ông Forsolk, nói về cánh cửa của mình"
---

Ở lối đi sau nhà kho có ba ngọn đèn, và không ngọn nào có công tắc riêng. Người thợ mắc đèn chỉ để lại ba cái móc trống. Mỗi móc treo được một sợi dây, và mỗi sợi dây muốn buộc vào bao nhiêu đèn cũng được. Ai kéo dây thì mọi đèn buộc vào dây ấy đều đổi: đang tối thì sáng, đang sáng thì tắt.

Trên cửa dẫn ra lối đi có ghi một số 3 thật to. "Là số đèn," Oliver nói. Ông Forsolk lắc đầu. Ông bảo, nếu mắc thêm ngọn đèn thứ tư sao cho lúc nào đèn ấy cũng sáng, tắt y như đèn 1, thì có bốn ngọn đèn mà số trên cửa vẫn là 3. Hai cánh cửa khác ghi số 8 và chữ "vô tận", vậy mà cho tới hôm nay chưa ai hỏi người ta đã đếm cái gì.

Oliver nhận phần mắc dây. Cậu buộc dây thứ nhất vào đèn 1 và 2, dây thứ hai vào đèn 2 và 3, dây thứ ba vào đèn 1 và 3. Như thế đèn nào cũng nối với hai dây, cậu giải thích, chắc chắn gấp đôi. Rồi cậu muốn thắp riêng đèn 1 để ngồi đọc báo.

![Hình 1. Ba ngọn đèn, ba sợi dây, và mỗi dây làm đổi hai đèn. Con mèo vừa kéo sợi dây bên trái.](figs/01-vi.svg)

Cậu kéo suốt mười lăm phút. Nhiều lần có hai đèn sáng, đôi lần chẳng đèn nào sáng, còn riêng đèn 1 thì không lần nào. Cậu kéo sai thứ tự, hay với những sợi dây này thì không thể làm được?

## Kéo hai lần là không kéo

Alice ghi đèn sáng là 1, đèn tối là 0. Vậy "chỉ đèn 1 sáng" là $(1,0,0)$, và ba đèn có $2\cdot2\cdot2=8$ trạng thái. Một sợi dây cũng là một bộ số như thế: dây thứ nhất của Oliver là $(1,1,0)$. Kéo dây nghĩa là cộng thêm bộ số của dây, từng vị trí một, trên đồng hồ hai giờ. Ở đó $1+1=0$: đèn đang sáng mà đổi thì tắt.

Vậy các trạng thái là các vector của $\mathbb F_2^3$, tức là các bộ ba số trên đồng hồ hai giờ, và câu hỏi của Oliver chính là câu hỏi ở truyện 1.3. Từ ba sợi dây pha được những vector nào? Lượng chỉ có thể là 0 hoặc 1, vì kéo cùng một dây hai lần thì như không kéo. Thứ tự cũng chẳng quan trọng, vì tổng không phụ thuộc thứ tự. Do đó chỉ có 8 cách kéo, và có thể thử hết.

| Kéo dây nào | Đèn nào sáng |
|---|---|
| không dây nào, hoặc cả ba | $(0,0,0)$ |
| dây một, hoặc dây hai và ba | $(1,1,0)$ |
| dây hai, hoặc dây một và ba | $(0,1,1)$ |
| dây ba, hoặc dây một và hai | $(1,0,1)$ |

Tám trạng thái mà chỉ được bốn, trạng thái nào cũng có hai cách. Dây thứ ba chẳng giúp được gì, vì $(1,1,0)+(0,1,1)=(1,0,1)$: kéo chung hai dây kia là thay được dây này. Không cần thử cũng biết được điều đó. Mỗi dây làm đổi hai đèn, nên trước khi kéo số đèn sáng là số chẵn thì kéo xong vẫn là số chẵn. Mà 1 là số lẻ.

![Hình 2. Dây của Oliver chỉ tới được bốn trong tám trạng thái, là những trạng thái có số đèn sáng chẵn. Con mèo muốn kéo bao lâu cũng vậy.](figs/02-vi.svg)

Với số thông thường, ba bộ số ấy lại là một cơ sở. Khi đó $(1,0,0)$ bằng một nửa của $(1,1,0)-(0,1,1)+(1,0,1)$, và hai đèn kia cũng làm như vậy, chỉ đổi dấu trừ sang bộ số khác. Nhưng trên đồng hồ hai giờ không có một nửa, vì $2=0$. Lại là trường quyết định.

::: {.verse}
**Ba sợi dây**

| Kéo dây thứ nhất, sáng hai.
| Dây hai: đèn giữa nhường vai đèn ngoài.
| Đếm xem: vẫn cứ là hai,
| Chẳng hơn chẳng kém, kéo hoài vẫn nguyên.
|
| Kéo ba dây, kéo liên miên,
| Muốn riêng một ngọn cháy lên, chẳng thành.
| Dây nào cũng đổi hai anh,
| Số đèn đang chẵn, loanh quanh chẵn đều.
:::

## Ba, sao không phải hai hay bốn?

Alice mắc dây khác: dây một vào đèn 1, dây hai vào đèn 1 và 2, dây ba vào cả ba đèn. Bây giờ muốn riêng đèn 2 sáng thì kéo dây một và dây hai, muốn riêng đèn 3 sáng thì kéo dây hai và dây ba. Đèn nào cũng thắp riêng được, và khi ấy mọi trạng thái khác cũng làm được.

![Hình 3. Dây của Alice, (1, 0, 0), (1, 1, 0) và (1, 1, 1), tới được đủ tám trạng thái, mỗi trạng thái chỉ có một cách.](figs/03-vi.svg)

Cô tự hỏi nếu khéo tay thì hai dây có đủ không. Không: hai dây thì có $2\cdot2=4$ cách kéo, nhiều nhất được 4 trạng thái. Còn bốn dây? Có 16 cách kéo mà chỉ có 8 trạng thái, nên có trạng thái ra theo hai cách, và các dây không độc lập tuyến tính. Lý do là đếm những lựa chọn tự do. Một trạng thái gồm ba lựa chọn: mỗi ngọn trong ba ngọn đèn sáng hay tối. Nếu $k$ sợi dây là một cơ sở thì mỗi trạng thái có đúng một cách kéo, mà một cách kéo gồm $k$ lựa chọn: mỗi dây kéo hay không kéo. Vậy có bao nhiêu cách kéo thì có bấy nhiêu trạng thái:

$$2^k=8,\qquad k=3.$$

Ai mắc dây ở lối đi này thì cứ mắc tùy ý. Nhưng nếu các dây là một cơ sở thì phải có ba dây. *Đây* chính là con số trên cửa: số phần tử của một cơ sở, cơ sở nào cũng như nhau. Ngọn đèn thứ tư bắt chước đèn 1 không thêm lựa chọn nào, nên con số vẫn là 3. Người ta gọi đó là **số chiều** của không gian, viết là $\dim V$.

Trên trường số hữu tỉ thì không đếm như vậy được, vì trừ $\{\mathbf 0\}$ ra, kệ nào cũng có vô hạn thứ. Ở đó ta thế lọ này vào chỗ lọ kia. Giả sử một họ gồm $n$ lọ cũ với tới tất cả, và có người mang đến những lọ mới độc lập tuyến tính. Hãy pha lọ mới đầu tiên từ các lọ cũ. Trong đó có một lọ cũ góp một lượng khác 0. Chia cho lượng này, ta pha được chính lọ cũ ấy từ lọ mới và các lọ cũ còn lại. Vậy lọ cũ đó được về nghỉ, lọ mới thế chỗ, mà vẫn với tới tất cả.

![Hình 4. Mỗi lọ mới cho một lọ cũ về nghỉ, và sau mỗi lần thế, hàng lọ vẫn với tới tất cả.](figs/04-vi.svg)

Cứ thế mà làm tiếp. Hãy pha lọ mới tiếp theo từ hàng lọ đang có. Chỉ dùng các lọ mới khác thì không pha được, nên trong cách pha phải có mặt ít nhất một lọ cũ, và lọ cũ ấy được về nghỉ. Mỗi lọ mới đến thì một lọ cũ đi. Vậy số lọ mới không nhiều hơn số lọ cũ. Nếu cả hai họ đều là cơ sở thì nói ngược lại cũng đúng, và hai số bằng nhau. Ta chỉ dùng mỗi phép chia cho một số khác 0, nên trên trường nào cũng làm được.

Còn sau cánh cửa ghi "vô tận"? Ở đó hai cơ sở bất kỳ của một không gian cũng có cùng số phần tử, theo nghĩa của tập F1: có một song ánh ghép từng phần tử của cơ sở này với từng phần tử của cơ sở kia. Ở đây ta tạm tin điều ấy. Nhưng "vô tận" có nhiều cỡ. Các lọ cho kệ công thức thì đánh số 1, 2, 3 và cứ thế được. Các lọ cho kệ dãy số vô tận thì không, như truyện 1.3 đã chỉ ra khi lượng là số hữu tỉ. Ông Forsolk thở dài, rồi viết thêm dưới chữ trên cửa: *có một kệ còn vô tận hơn*.

| Kệ | Một cơ sở | Số chiều |
|---|---|---|
| Trạng thái của ba ngọn đèn | $(1,0,0),(1,1,0),(1,1,1)$ | 3 |
| Trạng thái của Số Tám | một mặt số chỉ 1, các mặt khác chỉ 0 | 8 |
| Công thức có lũy thừa tới $x^3$ | $1,x,x^2,x^3$ | 4 |
| Mọi công thức | $1,x,x^2,\dots$ | vô tận, các lọ đánh số được |
| Mọi dãy số hữu tỉ vô tận | có tồn tại, chưa ai viết ra | vô tận, các lọ không đánh số được |

## Một không gian vẽ vừa tấm thẻ

Không gian có 8 điểm thì nhỏ đến mức vẽ được hết ra giấy. Một đường thẳng qua $\mathbf 0$ ở đây trông thế nào? Các bội của $v$ là $0v$ và $1v$, thế là hết. Vậy một đường thẳng gồm $\mathbf 0$ và đúng một điểm khác, và có 7 đường thẳng. Một mặt phẳng tạo bởi hai điểm khác nhau $u$ và $v$, đều khác $\mathbf 0$. Mặt phẳng ấy gồm bốn điểm $\mathbf 0$, $u$, $v$ và $u+v$.

Có bao nhiêu mặt phẳng? Với $u$ có 7 cách chọn, rồi với $v$ có 6 cách. Nhưng mỗi mặt phẳng đã bị đếm nhiều lần, vì trong ba điểm khác $\mathbf 0$ của mặt phẳng có $3\cdot2=6$ cách chọn như vậy. Do đó có $42:6=7$ mặt phẳng. Bảy đường thẳng và bảy mặt phẳng! Muốn vẽ, ta bỏ $\mathbf 0$ đi, chấm một chấm cho mỗi đường thẳng, kẻ một nét cho mỗi mặt phẳng.

![Hình 5. Bảy trạng thái khác 000. Ba chấm nằm trên một nét khi tổng của chúng là 000. Nét thứ bảy là vòng tròn. Các dây 110, 011 và 101 của Oliver nằm trên vòng tròn.](figs/05-vi.svg)

Giờ thì nhìn qua là biết ba sợi dây nào làm thành cơ sở: ba chấm **không** cùng nằm trên một nét. Bởi trên đồng hồ này, mỗi dây chỉ có kéo hoặc không kéo. Một dây thì không cho $\mathbf 0$, hai dây khác nhau cũng không triệt tiêu nhau. Vậy ba dây khác nhau chỉ cho $\mathbf 0$ khi kéo cả ba và tổng là 000, mà khi ấy ba chấm nằm trên một nét. Chọn ba chấm trong bảy chấm thì có 35 cách, trong đó 7 cách là các nét, nên còn 28 bộ dây tốt. Oliver đã vớ đúng một trong bảy bộ dây hỏng.

Bức vẽ này còn là một trò chơi thẻ bài. Mỗi chấm ứng với một hình, mỗi nét làm thành một thẻ, và trên thẻ vẽ ba hình của ba chấm thuộc nét ấy. Khi ấy hai thẻ bất kỳ có chung đúng một hình.

![Hình 6. Hình của bảy chấm, và bảy nét vẽ thành bảy thẻ. Lấy hai thẻ bất kỳ: có một hình nằm trên cả hai thẻ, và chỉ một hình.](figs/06-vi.svg)

Lý do nằm ở số chiều. Trong không gian ba chiều, hai mặt phẳng khác nhau cắt nhau theo một không gian con có số chiều $2+2-3=1$, tức là một đường thẳng, mà mỗi đường thẳng ở đây là một chấm. (Quy tắc với số 2, số 2 và số 3 ấy có từ tập A1, và chứng minh ở đó đúng trên mọi trường.)

## Con đường đã đi

![Hình 7. Con đường của truyện này. Con số trên cửa không phụ thuộc vào việc ai đã mắc dây.](figs/07-vi.svg)

::: {.verse}
**Con số trên cửa**

| Lọ bạn chọn một kiểu,
| Lọ tôi chọn một đằng.
| Đem hai bên ra đếm,
| Số lọ vẫn ngang bằng.
|
| Chẳng lọ nào ghi số,
| Ngoài cửa mới đề ra:
| Mấy lọ thành cơ sở,
| Ai chọn cũng là ba.
:::

Rốt cuộc Oliver cũng được ngồi đọc báo dưới đèn 1, nhờ dây của Alice. Con mèo kéo sợi dây thứ ba, thế là cậu đọc tiếp dưới đèn 2 và đèn 3. Cách đó một cánh cửa có tiếng gì ù ù. Sau cửa là những cỗ máy xếp trên kệ, nhưng tấm biển trên cửa để trống. Ông Forsolk không biết phải ghi số nào. Ông còn chẳng dám chắc máy móc mà cũng đem cộng với nhau được.

## Bí mật toán học

> Cho $V$ là không gian vector trên trường $F$.
>
> **Bổ đề thế:** nếu $v_1,\dots,v_n$ sinh ra $V$ và $w_1,\dots,w_m$ độc lập tuyến tính thì $m\le n$.
>
> **Định lý.** Hai cơ sở bất kỳ của $V$ có số phần tử bằng nhau. Với các cơ sở vô hạn, điều này nghĩa là có một song ánh giữa chúng.
>
> **Số chiều:** số phần tử của một cơ sở, viết là $\dim V$, hoặc $\dim_F V$ khi muốn nêu rõ trường. Nếu không có cơ sở hữu hạn, $V$ gọi là không gian vô hạn chiều.
>
> **Trường hữu hạn:** nếu $F$ có $q$ phần tử và $\dim V=n$ thì $V$ có $q^n$ phần tử. Khi ấy $V$ có $\dfrac{q^n-1}{q-1}$ không gian con một chiều.
>
> **Ví dụ:** $\mathbb F_2^3$ có 8 phần tử, 7 đường thẳng qua $\mathbf 0$ và 7 mặt phẳng qua $\mathbf 0$.

Cách đọc các ký hiệu: chữ $F$ nhỏ trong $\dim_F V$ cho biết được dùng những số nào làm lượng, và điều đó quan trọng. $\mathbb F_2^3$ là tập các bộ ba số trên đồng hồ hai giờ. Không gian $\{\mathbf 0\}$ có cơ sở là họ rỗng, và số chiều của không gian này là 0.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đèn và dây | Kéo hai lần là không kéo | Tính trong $\mathbb F_2^3$ bằng hai bàn tay |
| Bổ đề thế | Một lọ vào, một lọ ra | So hai họ trên trường nào cũng được |
| Số chiều | Con số trên cửa | Cần bao nhiêu lượng để ghi một vector, chọn cơ sở nào cũng vậy |
| $q^n$ | 8 trạng thái của ba ngọn đèn | Đếm số điểm của không gian trên trường hữu hạn |
| Bảy chấm, bảy nét | Những thẻ bài có chung một hình | Nhìn một lần thấy cả $\mathbb F_2^3$ |

## Thử nghĩ xem

1. Bốn ngọn đèn treo thành hàng, và mỗi dây trong bốn dây làm đổi hai đèn: 1 và 2, 2 và 3, 3 và 4, 4 và 1. Tới được bao nhiêu trạng thái?
2. Trong $\mathbb F_2^4$ có bao nhiêu đường thẳng và bao nhiêu mặt phẳng qua $\mathbf 0$?
3. Một mặt phẳng trong $\mathbb F_5^3$ có bao nhiêu điểm, và chứa bao nhiêu đường thẳng qua $\mathbf 0$?

::: {.answers}
**Lời giải.** 1. Tổng của cả bốn dây là $(0,0,0,0)$, nên bỏ dây thứ tư đi cũng được. Ba dây đầu độc lập tuyến tính, vì chỉ dây một có đèn 1, và bỏ dây một ra thì chỉ dây hai có đèn 2. Vậy có $2^3=8$ trạng thái, là những trạng thái có số đèn sáng chẵn. 2. Có $2^4-1=15$ đường thẳng. Với mặt phẳng, ta lại đếm cặp: có $15\cdot14$ cách chọn $u$ và $v$, mỗi mặt phẳng ứng với 6 cách, nên $210:6=35$. 3. Mặt phẳng có $5^2=25$ điểm. Trong 24 điểm khác $\mathbf 0$, mỗi đường thẳng chứa 4 điểm, nên có 6 đường thẳng.
:::

## Ghi chú lịch sử

**Những điểm làm bằng gì cũng được.** Bức vẽ bảy chấm được gọi là mặt phẳng Fano. Năm 1892, Gino Fano nghiên cứu những hình học chỉ có hữu hạn điểm. Mở đầu bài báo, ông viết rằng ông xét "một tập hợp tùy ý gồm những thứ có bản chất tùy ý", và gọi chúng là điểm cho gọn, chứ tên gọi chẳng liên quan gì tới bản chất. Trong hình học như thế, một điểm có thể là một chấm, một sợi dây hay một hình trên thẻ bài. Về sau Felix Klein mời ông sang Göttingen làm việc, và ông đã từ chối.

**Mười lăm cô nữ sinh.** Năm 1850, mục sư Thomas Kirkman ra một câu đố trên tờ "Lady's and Gentleman's Diary". Mười lăm cô nữ sinh đi dạo trong bảy ngày, mỗi hàng ba người, sao cho không hai cô nào đi cùng hàng quá một lần. Không gian $\mathbb F_2^4$ ở câu hỏi thứ hai giúp được ta: ở đó có 15 điểm khác $\mathbf 0$, và mỗi mặt phẳng trong 35 mặt phẳng là một hàng ba người. Chỉ còn phải chia 35 hàng cho 7 ngày, mỗi ngày năm hàng, và việc này làm được.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gino Fano" và "Thomas Penyngton Kirkman", MacTutor, University of St Andrews.*
