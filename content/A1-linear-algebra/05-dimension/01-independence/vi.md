---
title: Thừa một chiếc chìa khóa
form: 2
quote: "Tôi xoay một vòng là chốt đã ở nhà. Có ai hỏi chốt đi được bao xa đâu."
by: "Chiếc chìa trơn không có răng, treo cạnh cửa"
---

Sau lưng thư viện có một con phố ngắn đến nỗi bác đưa thư chỉ coi là một góc đường. Cánh cửa cuối phố là cửa hàng của bác Edmund. Tấm biển trên cửa ghi "Khóa, chìa, và sửa những thứ không sửa được". Bên trong, chìa khóa treo kín các xà nhà, thành ra ông khách nào cao một chút cũng phải vừa đi vừa vén chìa như người đi rừng vén lá.

Một buổi sáng, có người để lại trên quầy một chiếc hộp, ba chiếc chìa và một mẩu giấy. Hộp này mang đi đường xa, chìa thì nặng, chủ hộp muốn hỏi: có thể bỏ bớt một chiếc ở nhà không, và nếu được thì bỏ chiếc nào?

Oliver trả lời được ngay. Ba cái bánh thì hơn hai cái bánh, nên ba chiếc chìa cũng hơn hai chiếc chìa, cứ mang cả đi. Bác Edmund không nói gì. Bác đặt chiếc hộp dưới ngọn đèn rồi đưa chùm chìa cho Alice.

## Ổ khóa là cái nắp hộp

Nắp hộp là một mặt vuông phẳng, kẻ ô như giấy tập làm toán, chính giữa có một cái chốt đồng nho nhỏ. Alice tra chiếc chìa thứ nhất, vặn một vòng. Cái chốt trượt sang phía đông đúng một ô rồi đứng lại. Vặn nửa vòng thì nó trượt nửa ô. Vặn ngược lại thì nó lùi về.

![Hình 1. Nắp hộp nhìn từ trên xuống. Mỗi mũi tên cho biết một vòng chìa đẩy cái chốt đi đâu.](figs/01-vi.svg)

Đêm nào bộ máy đồng hồ trong hộp cũng chọn một chỗ khác trên nắp, và hộp chỉ mở khi cái chốt đứng đúng chỗ ấy. Vì thế chủ hộp phải đưa được chốt đến bất cứ chỗ nào. Còn nắp hộp thì rộng lắm, từ trước đến nay chưa ai đẩy được chốt ra tới mép.

| Chìa | Một vòng đẩy cái chốt | Viết thành vector |
|---|---|---:|
| $\mathbf u$ | sang đông 1 ô | $(1,0)$ |
| $\mathbf v$ | lên bắc 1 ô | $(0,1)$ |
| $\mathbf w$ | sang đông 1 ô và lên bắc 1 ô | $(1,1)$ |

Một cú đẩy có hướng và có độ dài, nên mỗi chiếc chìa là một vector. Vặn $\mathbf u$ hai vòng xuôi và $\mathbf v$ một vòng ngược thì chốt dời đi một đoạn $2\mathbf u-\mathbf v$. Một tổng như vậy, trước mỗi vector có ghi số vòng vặn, gọi là một **tổ hợp tuyến tính**. Các số vòng ấy là các **hệ số**.

## Chiếc chìa thứ ba không mở thêm được gì

Oliver vặn $\mathbf w$ một vòng, cái chốt chạy đến $(1,1)$. "Chỗ mới nhé!" cậu kêu lên. Alice đưa chốt về giữa, vặn $\mathbf u$ một vòng, vặn $\mathbf v$ một vòng, và cái chốt lại đứng đúng ở chỗ mới ấy.

![Hình 2. Một vòng w bằng một vòng u cộng một vòng v. Chỗ nào w đến được thì u và v cũng đến được.](figs/02-vi.svg)

Không phải chỉ một vòng mới thế. Cứ mỗi vòng $\mathbf w$, ta đổi lấy một vòng $\mathbf u$ và một vòng $\mathbf v$ là xong. Ví dụ:

$$2\mathbf u+\mathbf v+3\mathbf w=5\mathbf u+4\mathbf v$$

Ba chiếc chìa đưa được chốt đến đâu thì hai chiếc $\mathbf u$ và $\mathbf v$ cũng đưa được đến đó. Bỏ $\mathbf w$ ở nhà, chủ hộp không mất một chỗ nào.

Vậy $\mathbf w$ là chiếc vô dụng? Oliver lúc này đã đổi phe, chỉ chực ném nó vào sọt rác. Nhưng Alice giấu $\mathbf u$ vào tay áo, rồi dùng hai chiếc còn lại đẩy cái chốt sang đông đúng một ô.

| Chiếc bị giấu | Hai chiếc kia làm thay |
|---|---|
| $\mathbf w$ | $\mathbf w=\mathbf u+\mathbf v$ |
| $\mathbf u$ | $\mathbf u=\mathbf w-\mathbf v$ |
| $\mathbf v$ | $\mathbf v=\mathbf w-\mathbf u$ |

Bỏ chiếc nào trong ba chiếc cũng được. Chuyện thừa là chuyện của cả ba, nên phải có một câu hỏi đặt cho cả ba cùng lúc.

## Trò chơi về nhà

Câu hỏi ấy là một trò chơi. Cái chốt đang đứng ở giữa. Hãy vặn các chìa, ít nhất một chiếc, sao cho rốt cuộc cái chốt lại về giữa.

Với ba chiếc chìa này thì dễ: vặn $\mathbf u$ một vòng, $\mathbf v$ một vòng, rồi vặn ngược $\mathbf w$ một vòng.

$$\mathbf u+\mathbf v-\mathbf w=\mathbf 0$$

![Hình 3. Một chuyến đi vòng. Cái chốt sang đông, lên bắc, rồi chiếc chìa thứ ba đưa nó về nhà.](figs/03-vi.svg)

Ở đây $\mathbf 0$ là vector để cái chốt nằm yên tại chỗ. Muốn chốt ở nhà thì lúc nào cũng có một cách: để yên cả chùm chìa trên bàn. Cách ấy không cho ta biết gì về các chìa, nên trò chơi không tính. Vì vậy mới có mấy chữ "ít nhất một chiếc".

Một bộ vector gọi là **phụ thuộc tuyến tính** nếu trò chơi thắng được, nghĩa là có một chuyến đi vòng $c_1\mathbf v_1+\dots+c_k\mathbf v_k=\mathbf 0$ mà các hệ số không đồng thời bằng $0$. Bộ vector gọi là **độc lập tuyến tính** nếu không có cách nào thắng, nghĩa là cái chốt chỉ ở nhà khi không ai vặn chiếc nào.

::: {.verse}
**Ba chiếc chìa**

| Chìa một sang đông trước,
| Chìa hai lên bắc theo.
| Chìa ba xoay ngược lại,
| Kéo chốt về cái vèo.
|
| Cái chốt về chỗ cũ,
| Ba chìa nhìn mặt nhau:
| "Thừa mất một đứa nhé,
| Đứa nào về ngủ mau!"
:::

## Đứa nào được về ngủ?

Vì sao có chuyến đi vòng thì có chìa thừa? Trong chuyến vừa rồi, $\mathbf w$ có hệ số $-1$. Chuyển $\mathbf w$ sang vế bên kia, ta thấy ngay nó được ghép từ hai chiếc còn lại: $\mathbf w=\mathbf u+\mathbf v$. Nếu hệ số của nó là $5$, ta cũng chuyển vế như thế rồi chia cho $5$. Chiếc nào có hệ số khác $0$ cũng làm được như vậy.

Nhưng không ai chia được cho $0$. Bác Edmund lấy trên xà xuống ba chiếc khác: $\mathbf a=(1,0)$, $\mathbf b=(2,0)$ và $\mathbf c=(0,1)$. Với ba chiếc này trò chơi vẫn thắng được, vì vặn $\mathbf a$ hai vòng rồi vặn ngược $\mathbf b$ một vòng là chốt về nhà:

$$2\mathbf a-\mathbf b+0\,\mathbf c=\mathbf 0$$

Oliver bảo thừa một chiếc, và cậu đúng. Rồi cậu quẳng chiếc $\mathbf c$ đi, và cậu sai. Suốt buổi sáng hôm ấy, cái chốt cứ chạy qua chạy lại đông tây như tàu điện, và không thứ gì trong cửa hàng khiến nó lên phía bắc được nữa.

![Hình 4. Chìa a và chìa b đẩy trên cùng một đường. Chỉ có chìa c đẩy lên bắc, và trong chuyến đi vòng hệ số của nó bằng 0.](figs/04-vi.svg)

Vậy một bộ phụ thuộc có ít nhất một chiếc thừa, nhưng không phải lúc nào ta cũng được bỏ tùy ý. Phải nhìn vào hệ số trong chuyến đi vòng. Trong những chiếc có hệ số khác $0$, ta được để một chiếc ở nhà. Chiếc nào có hệ số bằng $0$ trong mọi chuyến đi vòng thì nhất định phải mang theo.

Cạnh cửa còn treo một chiếc chìa trơn, không có răng. Vặn chìa ấy một vòng, cái chốt không nhúc nhích. Thế là đã có một chiếc quay mà chốt vẫn ở nhà, trò chơi thắng ngay từ vòng đầu. Vì vậy, hễ trong bộ có vector $\mathbf 0$ thì bộ ấy phụ thuộc. Còn bộ chỉ có một vector thì độc lập, miễn là vector ấy khác $\mathbf 0$.

## Khác hướng nhau vẫn chưa đủ

Các chìa độc lập có cần đẩy vuông góc với nhau như đông với bắc không? Thử hai chiếc $\mathbf p=(2,1)$ và $\mathbf q=(1,2)$. Hai mũi tên này không vuông góc, chúng chếch lại gần nhau. Nếu vặn $c_1$ vòng và $c_2$ vòng mà chốt về nhà thì $2c_1+c_2=0$ và $c_1+2c_2=0$. Phương trình thứ nhất cho $c_2=-2c_1$. Thay vào phương trình thứ hai, ta được $-3c_1=0$. Cả hai hệ số đều bằng $0$, trò chơi không thắng được. Vậy $\mathbf p$ và $\mathbf q$ độc lập mà không cần góc vuông nào.

Với hai chiếc chìa, chỉ cần không chiếc nào là bội của chiếc kia. Vì nếu có chuyến đi vòng thì một trong hai hệ số khác $0$, chia cho hệ số ấy là một chiếc thành bội của chiếc kia ngay. Từ đó ta dễ đoán rằng ba chiếc đẩy theo ba hướng khác nhau thì độc lập. Nhưng $\mathbf u$, $\mathbf v$, $\mathbf w$ có ba hướng khác nhau mà vẫn thừa. Trên một nắp hộp phẳng, ba chiếc chìa bao giờ cũng thừa, và Hình 5 cho biết vì sao.

![Hình 5. Hai chìa p và q phủ lên nắp hộp một tấm lưới nghiêng. Chìa thứ ba r đẩy đến đâu cũng rơi vào lưới, nên p và q làm thay được.](figs/05-vi.svg)

Hai chiếc chìa khác hướng phủ lên nắp hộp một tấm lưới nghiêng, và chỗ nằm giữa các đường lưới thì tới được bằng nửa vòng, một phần ba vòng, hay phần nào của vòng cũng được. Vậy là $\mathbf p$ và $\mathbf q$ đã đến được mọi chỗ. Chiếc thứ ba đẩy chốt đến đâu, hai chiếc này cũng đến được đấy. Chẳng hạn $\mathbf r=(4,5)$ chính là $\mathbf p+2\mathbf q$. Còn nếu trong ba chiếc có hai chiếc cùng hướng hoặc ngược hướng thì chỉ hai chiếc ấy đã đủ thắng trò chơi.

## Khi không vẽ được những chiếc chìa

Bác Edmund có cả loại hộp nắp nâng lên được. Ở đó cái chốt đi theo ba phía, đông, bắc và lên cao, nên mỗi chiếc chìa có ba con số. Nhìn ba chiếc $(1,2,1)$, $(2,1,3)$ và $(4,5,5)$ thì không thể biết chúng có độc lập hay không. Vậy ta chơi trò chơi bằng chữ. Giả sử vặn $x$, $y$, $z$ vòng thì chốt về nhà. Mỗi phía cho một phương trình có vế phải bằng $0$:

$$\begin{aligned}x+2y+4z&=0\\2x+y+5z&=0\\x+3y+5z&=0\end{aligned}$$

Phép khử Gauss ở Chương 2 lấy một phương trình trừ đi bội của phương trình khác, cho đến khi hệ có hình bậc thang, mà nghiệm vẫn y nguyên. Hình 6 chỉ ghi lại các hệ số.

![Hình 6. Phần trên: chìa thứ ba là (4, 5, 5), hàng cuối chỉ còn số 0. Phần dưới: chìa thứ ba khác đi một con số, và cột nào cũng có phần tử trụ.](figs/06-vi.svg)

Ở phần trên, hàng cuối chỉ còn số $0$. Không còn phương trình nào buộc $z$ phải bằng bao nhiêu, nên ta được tùy ý chọn $z$, và số nào khác $0$ cũng thắng. Ta chọn $z=-1$. Khi ấy hàng thứ hai cho $y=1$, hàng thứ nhất cho $x=2$. Trò chơi thắng, và $(4,5,5)$ bằng hai lần chìa thứ nhất cộng với chìa thứ hai.

Ở phần dưới, người ta đã giũa chiếc chìa thứ ba một chút, con số cuối của nó là $6$ chứ không phải $5$. Bây giờ cột nào cũng có một phần tử trụ, tức là con số đứng đầu một bậc thang, tô màu cam. Hàng cuối cho $z=0$, hàng trên nó cho $y=0$, hàng đầu cho $x=0$. Chỉ khi để yên cả chùm chìa thì chốt mới ở nhà, nên ba chiếc này độc lập. Nói chung, các vector độc lập khi phép khử tìm được phần tử trụ ở mọi cột.

## Sổ sách của bác Edmund

Câu hỏi này không chỉ dành cho chìa khóa. Trong sổ của bác Edmund có ba cột.

| Đơn hàng | Tiền hàng | Tiền gửi | Tổng cộng |
|---|---:|---:|---:|
| Chìa đồng hồ | 10 | 2 | 12 |
| Chìa tủ | 7 | 3 | 10 |
| Chìa cửa cho mèo | 15 | 2 | 17 |

Mỗi cột là một vector, và tiền hàng cộng tiền gửi trừ tổng cộng thì được $\mathbf 0$. Ba cột ấy phụ thuộc. Lỡ có đổ mực lên một cột, hai cột kia cho ta tính lại đủ, nên ba cột không cho biết nhiều hơn hai cột. Người làm việc với những bảng số lớn thường tìm các cột như thế trước tiên, vì chúng chỉ chiếm chỗ mà không cho biết thêm điều gì.

Đa thức, mà Chương 4 đã coi là vector, cũng thử được như vậy. Bộ $1+x$, $x+x^2$, $1+2x+x^2$ phụ thuộc, vì đa thức thứ ba là tổng của hai đa thức đầu.

## Con đường đã đi

![Hình 7. Cách hỏi xem một bộ chìa có chiếc nào thừa hay không.](figs/07-vi.svg)

Bây giờ thì trả lời được mẩu giấy. Có thể để một chiếc ở nhà, chiếc nào cũng được, vì trong chuyến đi vòng của $\mathbf u$, $\mathbf v$, $\mathbf w$ không hệ số nào bằng $0$. Nhưng chỉ một chiếc thôi. Hai chiếc bất kỳ trong ba chiếc có hướng khác nhau nên chúng độc lập, còn nếu chỉ mang một chiếc thì cái chốt chỉ chạy được trên một đường thẳng.

::: {.verse}
**Trước khi lên đường**

| Chốt đi một chuyến lại về,
| Chìa nào có góp, hãy đề tên ra.
| Một trong số ấy ở nhà,
| Những chìa còn lại vẫn là đủ dùng.
| Chìa nào chẳng góp chuyến chung
| Thì không ai thế, giữ cùng hành trang.
| Nếu như chìa ngủ cả hàng
| Chốt kia mới đứng, thì mang cả bầy.
:::

Alice viết câu trả lời vào mặt sau mẩu giấy. Trong lúc chờ mực khô, bác Edmund mở chiếc tủ lớn. Bác định treo một chiếc chìa mới, nhưng móc nào cũng đã có chìa. Nếu một chiếc vào thì một chiếc phải ra, vậy trong những chiếc cũ, nên gỡ chiếc nào?

## Bí mật toán học

> **Định nghĩa.** Các vector $\mathbf v_1,\dots,\mathbf v_k$ là **độc lập tuyến tính** nếu $c_1\mathbf v_1+\dots+c_k\mathbf v_k=\mathbf 0$ chỉ xảy ra khi $c_1=\dots=c_k=0$. Trong trường hợp ngược lại, chúng là **phụ thuộc tuyến tính**.
>
> **Định lý 1.** Với $k\ge2$, bộ vector phụ thuộc khi và chỉ khi có ít nhất một vector là tổ hợp tuyến tính của các vector còn lại. Trong một tổ hợp cho kết quả $\mathbf 0$, vector nào có hệ số $\ne0$ thì viết được theo các vector còn lại.
>
> **Định lý 2.** Các cột của ma trận $A$ độc lập khi và chỉ khi $A\mathbf x=\mathbf 0$ chỉ có nghiệm $\mathbf x=\mathbf 0$. Điều này xảy ra khi và chỉ khi phép khử cho một phần tử trụ ở mỗi cột.

Các chữ $c_1,\dots,c_k$ là số vòng vặn của chìa thứ $1$ đến chìa thứ $k$. Trong Định lý 2, các chìa là các cột của bảng số $A$, còn $\mathbf x$ là danh sách số vòng. Như ở Chương 3, $A\mathbf x$ khi ấy là chỗ cái chốt dừng lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổ hợp tuyến tính | Mỗi chìa vặn một số vòng | Nói cách đi đến một chỗ |
| Phụ thuộc | Có vặn chìa mà chốt vẫn về nhà | Biết rằng có một vector thừa |
| Độc lập | Chốt chỉ ở nhà khi chìa nằm yên trên bàn | Biết rằng không bỏ được vector nào |
| Hệ số 0 trong mọi chuyến đi vòng | Chiếc chìa duy nhất đẩy lên bắc | Biết vector nào không được bỏ |
| Phần tử trụ ở mỗi cột | Cầu thang không thiếu bậc nào | Thử những vector không vẽ được |

## Thử nghĩ xem

1. Một bộ chìa độc lập. Bác Edmund lấy bớt một chiếc. Những chiếc còn lại có thể thành phụ thuộc không?
2. Trên quầy có $\mathbf u=(1,0)$ và $\mathbf v=(0,1)$. Thêm chiếc chìa thứ ba nào thì cả bộ vẫn độc lập?
3. Oliver tìm được hai chiếc chìa giống hệt nhau. Bộ nào chứa cả hai chiếc ấy có chắc là phụ thuộc không, dù các chiếc khác thế nào?

::: {.answers}
**Lời giải.** 1. Không. Một chuyến đi vòng của những chiếc còn lại cũng là một chuyến đi vòng của cả bộ, trong đó chiếc bị lấy ra có hệ số $0$. 2. Không có chiếc nào. Hai chiếc kia đã đến được mọi chỗ trên nắp hộp, nên chúng làm thay được mọi chiếc thứ ba. 3. Chắc. Vặn chiếc này một vòng xuôi, chiếc kia một vòng ngược là chốt về nhà, còn các chiếc khác cứ để yên trên bàn.
:::

## Ghi chú lịch sử

**Chiếc rương ba chìa.** Năm 1559, chính quyền của nữ hoàng Elizabeth I ra lệnh cho mỗi giáo xứ ở nước Anh phải có một chiếc rương chắc chắn để đựng tiền giúp người nghèo. Nắp rương có một cái lỗ, và rương có ba chìa. Một chìa do linh mục giữ, hai chìa kia giao cho hai người trông coi nhà thờ hoặc hai người ngay thẳng khác trong giáo xứ. Chiếc rương như vậy chỉ giữ được tiền khi không chìa nào làm thay được chìa khác. Người khách của bác Edmund cũng có ba chìa, nhưng ở đó hai chiếc bất kỳ làm thay được chiếc còn lại.

*Nguồn: The Injunctions of 1559, điều 25, Hanover Historical Texts Project.*

**Một cái tên lâu đời.** Cụm từ "linearly independent" (độc lập tuyến tính) có trong một bài báo năm 1841 của James Joseph Sylvester, còn "linear independence" có trong một bài năm 1846 của William Rowan Hamilton về các quaternion. Bài của Sylvester nói về các hệ phương trình. Câu hỏi của truyện này cũng từ đó mà ra: hệ có nghiệm nào mà các số không đồng thời bằng $0$ hay không?

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục L, MacTutor.*
