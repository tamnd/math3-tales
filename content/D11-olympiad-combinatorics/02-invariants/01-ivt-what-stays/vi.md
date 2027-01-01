---
title: Xóa hai số, viết một số
form: 2
quote: "Sáng nay tôi còn là mười con số. Đến trưa tôi chỉ còn là số 1, và chưa bao giờ tôi thấy mình cô đọng đến thế."
by: "Tấm bảng đen ở gian thứ hai"
---

Phấn dính trên tóc Oliver, trên cả hai khuỷu tay và, chẳng hiểu vì sao, trong chiếc giày bên trái. Cậu đã đứng nửa tiếng đồng hồ trước một tấm bảng đen, trong gian thứ hai của khu trò chơi cũ trên cầu tàu. Cô bé Alice ngồi trên một thùng trà bên cạnh, ghi lại từng lần thử hỏng. Sau chiếc bàn dài là một ông có rất nhiều cốc, cái nào cũng úp, và ông chỉ mong có người hỏi dưới cốc có gì. Ở đây ai cũng gọi ông là người giữ cốc. Chiều hôm ấy trước mặt ông chỉ có một chiếc cốc. Ông bảo dưới cốc là chìa khóa tủ bánh quy, và ai làm cho tấm bảng kết thúc bằng số 0 thì được nhấc cốc lên. Đến giờ trên giấy đã có ba hàng, mà số 0 vẫn chưa thấy.

Là Oliver chưa làm được, hay là không ai làm được?

## Xóa hai, viết một

Trên bảng có các số từ $1$ đến $10$. Mỗi nước đi, người chơi xóa hai số tùy ý rồi viết hiệu của chúng, số lớn trừ số nhỏ. Hai số bằng nhau thì hiệu là $0$. Xóa $7$ và $4$ thì viết $3$. Khi ấy trên bảng có hai số $3$, và như thế vẫn đúng luật.

![Hình 1. Nước đi đầu tiên của một ván. Hai số ra đi, một số đến thay, nên bảng bớt một số.](figs/01-vi.svg)

Sau chín nước đi, trên bảng còn đúng một số. Số ấy có thể là $0$ không?

Bạn hãy chơi thử trước khi đọc tiếp. Viết mười số lên mười mẩu giấy, để sẵn vài mẩu giấy trắng cho các hiệu. Chơi ba ván, mỗi ván chỉ cần ghi lại số cuối cùng. Chúng tôi chờ được. Ở đây có trà, tuy rằng chưa có bánh.

Ván đầu của Oliver rất ngăn nắp. Cậu luôn chọn hai số đứng cạnh nhau: $10$ và $9$, rồi $8$ và $7$, cứ như vậy. Cậu được năm số $1$, sau đó là hai số $0$ cùng một số $1$, và cuối cùng là $1$.

![Hình 2. Ván đầu của Oliver. Mỗi ô là hiệu của hai ô ngay phía trên. Số cuối cùng là 1.](figs/02-vi.svg)

Ván thứ hai, cậu luôn chọn hai số hơn kém nhau năm đơn vị: $10$ và $5$, rồi $9$ và $4$, cứ như vậy. Cậu được năm số $5$, sau đó là hai số $0$ cùng một số $5$, và cuối cùng là $5$. Ván thứ ba, cậu bắt đầu với $10$ và $1$, lấy số $9$ vừa viết ghép với $2$, lấy số $7$ mới ghép với $3$, và lần lượt như thế đến số $9$ cũ. Ván ấy kết thúc ở $7$. Một bà cầm ô che nắng khuyên cậu ấn phấn mạnh tay hơn.

Vậy là ba ván, không ván nào ra $0$. Điều đó chứng minh được gì? Chẳng được gì cả. Nước đầu tiên có $45$ cách chọn hai số, nước thứ hai có $36$ cách, và ít dần cho đến nước cuối. Nhân tất cả lại thì có $2\,571\,912\,000$ ván khác nhau. Ai chơi mỗi phút một ván, suốt ngày đêm, sẽ cần chừng $4900$ năm. Những lần hỏng đã ghi chỉ kể lại những gì chưa thành. Muốn nói "không ai làm được" thì phải có một lý do đúng cho tất cả các ván cùng một lúc.

## Điều mà viên phấn không chạm tới

Alice nhận thấy các số trên bảng nhảy nhót lung tung quá, không thể theo dõi được. Cô bèn tìm một thứ buồn tẻ hơn. Sau mỗi nước đi trong ván đầu của Oliver, cô cộng tất cả các số trên bảng lại.

![Hình 3. Tổng của tất cả các số trên bảng, trước nước đầu tiên và sau mỗi nước trong chín nước của ván đầu.](figs/03-vi.svg)

Tổng giảm xuống, đôi khi đứng yên. Nhưng bạn hãy đọc lại các số dưới hình: $55$, $37$, $23$, $13$, $7$. Số nào cũng lẻ, và các số phía sau cũng vậy. Phải chăng đó chỉ là chuyện tình cờ của riêng ván này?

Alice xếp bảy hạt đậu lên bàn, rồi xếp bốn hạt thành một hàng bên dưới. Đó là hai số $7$ và $4$. Mỗi hạt ở hàng ngắn rủ một hạt ở hàng dài đi cùng, và từng đôi một rời khỏi bàn. Còn lại ba hạt, đúng bằng số phải viết lên bảng.

![Hình 4. Bảy hạt đậu và bốn hạt đậu. Bốn đôi ra đi, ba hạt không có bạn chính là hiệu.](figs/04-vi.svg)

Thế là tám hạt đã đi, tức là bốn đôi. Với hai số bất kỳ, gọi $a$ là số lớn hơn và $b$ là số nhỏ hơn. Trước nước đi, hai số góp vào tổng $a+b$. Sau nước đi, phần góp ấy là $a-b$.

$$
(a+b)-(a-b)=2b
$$

Phần mất đi bằng hai lần số nhỏ, và số ấy bao giờ cũng chẵn. Hai số bị xóa chỉ có thể thuộc một trong ba loại sau.

| Hai số bị xóa | Ví dụ | Tổng của hai số | Số viết vào | Phần mất đi |
|---|---|---:|---:|---:|
| cùng chẵn | $10$ và $4$ | $14$ | $6$ | $8$ |
| cùng lẻ | $9$ và $5$ | $14$ | $4$ | $10$ |
| một chẵn, một lẻ | $8$ và $3$ | $11$ | $5$ | $6$ |

Lấy một số lẻ trừ đi một số chẵn thì còn một số lẻ. Lúc đầu tổng là $1+2+\dots+10=55$. Sau một nước, tổng lẻ, vì thế sau hai nước tổng cũng lẻ, sau ba nước cũng vậy, và lần lượt như thế đến nước thứ chín. Khi chỉ còn một số thì số ấy chính là tổng. Vậy số cuối cùng là số lẻ, còn $0$ là số chẵn.

Chuyện đến đây là xong. Chẳng ai phải ngồi chơi bốn nghìn chín trăm năm mới biết rằng số $0$ không bao giờ xuất hiện.

::: {.verse}
**Miếng bọt biển**

| Bảy và bốn, xóa cả đôi,
| Còn ba trên bảng, tám rơi xuống sàn.
| Cặp nào cặp ấy đều tan,
| Tổng đang lẻ sẵn vẫn mang lẻ hoài.
| Xóa cho chín lượt kéo dài,
| Trơ ra số lẻ không ai sánh đôi.
| Số 0 thì chẵn mất rồi,
| Nên không xuất hiện ở nơi cuối cùng.
:::

## Tên gọi của điều ấy

Một điều mà không nước đi hợp lệ nào làm thay đổi được gọi là một **bất biến**. Ở đây bất biến không phải là tổng, vì tổng đi từ $55$ xuống tận $1$. Bất biến là câu trả lời cho câu hỏi "Tổng chẵn hay lẻ?", người ta gọi là **tính chẵn lẻ** của tổng.

Có một bức tranh cho thấy bất biến làm được gì. Gọi mỗi tấm bảng có thể gặp trong ván chơi là một **trạng thái**, rồi vẽ cho mỗi nước đi một mũi tên. Với mười số, bản đồ ấy sẽ phủ kín các bức tường của gian phòng, nên đây là bản đồ cho ba số $1$, $2$, $3$.

![Hình 5. Tất cả các ván với ba số 1, 2 và 3. Cạnh mỗi trạng thái là tổng của nó. Trên bản đồ này tổng nào cũng chẵn.](figs/05-vi.svg)

Bản đồ nhỏ bắt đầu với tổng $6$ và không bao giờ rời khỏi những trạng thái có tổng chẵn. Ván của Oliver bắt đầu với $55$ và không bao giờ rời khỏi những trạng thái có tổng lẻ. Bạn có thể hình dung hai căn phòng có một bức tường ở giữa, và bức tường ấy không có cửa. Muốn chứng minh rằng không thể tới đích, cần kiểm tra ba điều. Ván chơi bắt đầu ở phòng nào? Mỗi loại nước đi có ở lại trong phòng của mình không? Và đích có nằm ở phòng bên kia không? Ở đây câu trả lời là: ở phòng lẻ; có, vì mỗi nước lấy bớt $2b$; có, vì $0$ là số chẵn. Không cần theo một ván nào đến tận cuối.

## Điều mà bất biến không nói

Oliver lập danh sách những số có thể còn lại sau cùng, gồm mọi số lẻ đến $9$, và khá hài lòng. Alice hỏi làm sao cậu biết số $9$ có thể xuất hiện. Cậu không biết. Tổng chỉ nói rằng $0$, $2$, $4$, $6$, $8$ và $10$ không thể xuất hiện. Về các số khác, tổng im lặng. Không bị cấm chưa có nghĩa là làm được.

Vậy phải có người chỉ ra cách làm. Hãy giữ lại $10$ và $1$. Tám số kia ghép thành bốn cặp đứng cạnh nhau: $2$ và $3$, $4$ và $5$, $6$ và $7$, $8$ và $9$. Chúng cho bốn số $1$, bốn số này cho hai số $0$, và hai số này cho một số $0$. Bây giờ $10-1=9$, rồi $9-0=9$.

![Hình 6. Một cách để được 9. Tám số tự triệt tiêu lẫn nhau, còn 10 và 1 để dành đến cuối.](figs/06-vi.svg)

Mẹo này dùng được cho mọi số lẻ từ $1$ đến $9$. Hãy giữ lại số $1$ và số lớn hơn số mình muốn một đơn vị.

| Muốn được | Giữ lại | Các cặp cuối cùng thành $0$ |
|---:|---|---|
| $1$ | $2$ và $1$ | $3;4$ và $5;6$ và $7;8$ và $9;10$ |
| $3$ | $4$ và $1$ | $2;3$ và $5;6$ và $7;8$ và $9;10$ |
| $5$ | $6$ và $1$ | $2;3$ và $4;5$ và $7;8$ và $9;10$ |
| $7$ | $8$ và $1$ | $2;3$ và $4;5$ và $6;7$ và $9;10$ |
| $9$ | $10$ và $1$ | $2;3$ và $4;5$ và $6;7$ và $8;9$ |

Số lớn hơn $10$ không thể xuất hiện, vì hiệu không bao giờ vượt quá số lớn trong hai số. Bây giờ câu trả lời mới trọn vẹn. Số cuối cùng có thể là $1$, $3$, $5$, $7$ hoặc $9$, ngoài ra không còn số nào khác.

![Hình 7. Những số cuối cùng mà ta có thể nghĩ tới. Tổng cấm cả hàng dưới, còn bảng vừa rồi chỉ cách đi đến từng số ở hàng trên.](figs/07-vi.svg)

Đây là hai việc khác nhau, và mỗi khi đề bài viết "tìm tất cả", bạn cần cả hai.

Còn với các số từ $1$ đến $8$ thì sao? Tổng của chúng là $36$, một số chẵn, nên bất biến không phản đối số $0$. Ở đây cũng phải chỉ ra một cách làm, và ván ngăn nắp của Oliver là đủ: $1;1;1;1$, rồi $0;0$, rồi $0$.

Làm sao nhận ra một bài toán đang cần bất biến? Chỉ có vài loại nước đi, được dùng theo thứ tự tùy ý, và đề bài hỏi có *bao giờ* gặp được một trạng thái nào đó không. Số ván nhiều đến mức không thể thử hết, dù mỗi ván chỉ có chín nước. Gặp dấu hiệu ấy, bạn đừng chạy theo các nước đi. Hãy cộng một thứ gì đó, đếm một thứ gì đó, và tìm xem mỗi loại nước đi để yên điều gì.

## Con đường đã đi

Alice ghim lên tường, bên cạnh những lần thử hỏng, một mảnh giấy có hai hàng chữ: *Lúc đầu tổng là số lẻ, và mỗi nước đi lấy bớt một số chẵn. Vì thế số cuối cùng không bao giờ là 0.* Người giữ cốc đọc đi đọc lại, rồi tự tay nhấc chiếc cốc lên. Bên dưới chẳng có chiếc chìa khóa nào. "Chìa cắm sẵn trên cửa tủ từ sáng," ông nói. "Tôi chỉ muốn xem có ai mang đến cho tôi một lý do không."

![Hình 8. Từ ba ván hỏng đến một lý do, rồi đến câu trả lời trọn vẹn.](figs/08-vi.svg)

::: {.verse}
**Mảnh giấy trên tường**

| Ngàn lần thử chẳng nên công,
| Vẫn chưa thể nói rằng không có đường.
| Hãy xem từng bước cho tường
| Có gì giữ mãi, không nhường, không thay.
| Đầu mang dấu ấy trong tay,
| Đích mang dấu khác, lối này chẳng thông.
:::

Trong lúc hai bạn ăn bánh, ông lấy thêm sáu chiếc cốc trên giá xuống. Ông úp cả bảy chiếc thành một hàng trên bàn rồi giơ hai bàn tay lên. Hai tay, hai cốc, không hơn không kém, còn số nước đi thì tùy thích. Cuối cùng có thể làm cho cả bảy chiếc cùng đứng ngửa miệng lên không?

## Bí mật toán học

> **Nếu trạng thái ban đầu có một tính chất, và không nước đi hợp lệ nào làm mất tính chất ấy, thì mọi trạng thái đến được đều có tính chất ấy. Vì vậy, một trạng thái không có tính chất ấy thì không bao giờ đến được.**

Trên tấm bảng, tính chất đó là "tổng là số lẻ". Viết bằng ký hiệu, với $a\ge b$ là hai số bị xóa:

$$
S_{\text{mới}}=S-(a+b)+(a-b)=S-2b
$$

Công thức này đọc như sau: tổng mới bằng tổng cũ, bỏ đi hai số cũ, thêm vào số mới, và như thế là tổng cũ trừ đi hai lần số nhỏ. Vì vậy $S_{\text{mới}}$ và $S$ cùng chẵn hoặc cùng lẻ.

Câu trong khung chỉ dùng được theo một chiều. Một trạng thái có tính chất ấy vẫn có thể không đến được. Với $1$, $3$, $5$, $7$ và $9$, ta đã phải tìm cách đi cho từng số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bất biến | Hai căn phòng, ở giữa không có cửa | Chứng tỏ một trạng thái không bao giờ đến được |
| Ba điều phải kiểm tra | Bắt đầu ở phòng nào? Mỗi loại nước đi có ở lại phòng ấy không? Đích có ở phòng kia không? | Thay cho việc xét mọi ván chơi |
| Tính chẵn lẻ của tổng | Những hạt đậu ra đi từng đôi | Cho những nước đi làm tổng thay đổi một số chẵn |
| Một cách làm | Giữ lại $10$ và $1$, để các số kia tự triệt tiêu | Chứng tỏ một trạng thái đến được |

## Thử nghĩ xem

1. Trên bảng có các số từ $1$ đến $11$. Số cuối cùng có thể là $0$ không? Hãy đưa ra một lý do hoặc một cách làm.
2. Trên một tấm bảng khác có ba số $2$, $5$ và $9$. Oliver nói rằng tổng là số chẵn, nên số cuối cùng có thể là bất kỳ số chẵn nào không quá $9$. Thật ra những số nào xuất hiện?
3. Alice đổi luật. Bây giờ người chơi viết *tổng* của hai số, chứ không viết hiệu. Nếu bắt đầu với các số từ $1$ đến $10$ thì số cuối cùng là bao nhiêu? Bất biến ở đây là gì?

::: {.answers}
**Lời giải.**

1. Có thể. Tổng là $66$ nên không có gì cấm, và đây là một cách: $3-2=1$, số $1$ này cùng với số $1$ có sẵn cho $0$. Tám số từ $4$ đến $11$ ghép thành bốn cặp đứng cạnh nhau và trở thành $0$ như lúc nãy. Cuối cùng $0-0=0$.
2. Chỉ có $2$ và $6$. Có đúng ba ván: $5-2=3$ và $9-3=6$; $9-2=7$ và $7-5=2$; $9-5=4$ và $4-2=2$. Tổng cho phép cả $0$, $4$ và $8$, nhưng không ván nào dẫn đến đó.
3. Luôn là $55$. Bây giờ cả tổng là bất biến, chứ không riêng tính chẵn lẻ của tổng. Mỗi nước đi lấy ra $a$ và $b$ rồi trả lại $a+b$.
:::

## Ghi chú lịch sử

**Ai đặt ra từ này?** Đó là James Joseph Sylvester, năm 1851. Trong một bài báo trên tạp chí Philosophical Magazine, ông viết về hai biểu thức lập được từ các hệ số của một đa thức, và đề nghị từ nay gọi chúng là *Invariants*, tức là các bất biến. Nước đi của ông không liên quan gì đến miếng bọt biển: người ta thay các chữ cũ bằng chữ mới, và sau đó đa thức trông khác hẳn. Nhưng ý tưởng vẫn là ý tưởng trên tấm bảng đen. Mọi thứ đều được viết lại, và ta tìm xem cái gì còn nguyên như cũ.

*Nguồn: Earliest Known Uses of Some of the Words of Mathematics, letter I, mục "Invariant", mathshistory.st-andrews.ac.uk.*
