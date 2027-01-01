---
title: Bảy chiếc cốc, hai bàn tay
form: 2
quote: "Hôm nay tôi bị lật hơn bốn mươi lần, và đến giờ vẫn chưa biết đầu nào của mình là mái nhà."
by: "Chiếc cốc thứ bảy, đếm từ bên trái"
---

Muốn bưng hai cốc trà cho đúng cách thì mỗi tay một cốc. Muốn chơi trò chơi trên chiếc bàn dài này, bạn cũng chỉ cần biết có vậy. Chủ bàn là một người đàn ông mặc áo gi-lê xám, tay áo đầy vụn bánh, cả cầu tàu gọi ông là người giữ cốc. Ông biểu diễn trò ấy cho một đám đông xem, và ở hàng đầu có cô bé Alice cùng bạn của cô là Oliver. Bảy chiếc cốc đứng thành hàng. Sáu chiếc úp, riêng chiếc thứ nhất đứng ngửa. Mỗi lần, ông cầm hai chiếc và lật cả hai. Cạch, cạch, cạch, ba nước, và cả bảy chiếc đều ngửa. Mọi người vỗ tay. Sau đó ông úp cả bảy chiếc xuống rồi mời đám đông làm lại. Chỉ khác có một chiếc cốc, ông bảo, ai lại bận tâm vì một chiếc cốc?

Chẳng ai bận tâm. Nhưng bây giờ có còn làm được nữa không?

## Luật của hai bàn tay

Bảy chiếc cốc đang úp. Mỗi nước đi, người chơi lật đúng hai chiếc, hai chiếc nào cũng được: chiếc đang úp thành ngửa, chiếc đang ngửa thành úp. Được đi bao nhiêu nước tùy thích, và một chiếc cốc được lật nhiều lần. Đích đến là cả bảy chiếc cùng ngửa.

![Hình 1. Lúc đầu và đích đến. Mỗi nước đi lật đúng hai chiếc cốc. N là cốc ngửa, U là cốc úp.](figs/01-vi.svg)

Bạn hãy thử xem. Có bảy chiếc cốc thì tốt nhất, nhưng bảy đồng xu cũng được, mặt ngửa thay cho cốc ngửa. Chơi năm phút, và sau mỗi nước hãy ghi lại có bao nhiêu chiếc đang ngửa.

Oliver lật cốc $1$ và $2$, rồi $3$ và $4$, rồi $5$ và $6$. Sáu chiếc đã ngửa, chỉ còn chiếc thứ bảy đang úp. Gần quá rồi! Cậu lật chiếc thứ bảy, và vì tay kia cũng phải có một chiếc, cậu lật luôn chiếc thứ sáu. Chiếc thứ bảy ngửa lên thì chiếc thứ sáu úp xuống. Cậu lật chiếc thứ sáu cùng với chiếc thứ hai, và bây giờ đến lượt chiếc thứ hai úp.

![Hình 2. Năm nước đi của Oliver. Hai chiếc được khoanh tròn là hai chiếc cậu sắp lật. Từ nước thứ ba trở đi, lúc nào cũng còn sót một chiếc.](figs/02-vi.svg)

"Nhanh tay lên!" có người gọi. "Bắt đầu từ đầu bên kia ấy!" người khác gọi. Một ông khách xin được trò chuyện với chiếc cốc cuối cùng, đến khi chiếc cốc ấy lơ đễnh mà ngửa lên thì thôi. Oliver thử làm nhanh, rồi thử từ đầu bên kia. Chiếc cốc cuối cùng cứ đổi chỗ, nhưng lúc nào cũng có một chiếc cốc cuối cùng.

## Hai bàn tay làm được gì với một con số

Oliver đã ghi được $0;2;4;6;6;6$. Alice không nhìn những chiếc cốc nữa. Cô nhìn các số này và tự hỏi một nước đi làm được gì với số cốc ngửa. Dù cầm hai chiếc nào trong bảy chiếc thì cũng chỉ có ba trường hợp.

| Hai chiếc cốc lúc trước | Hai chiếc cốc lúc sau | Số cốc ngửa |
|---|---|---|
| cùng úp | cùng ngửa | tăng $2$ |
| một úp, một ngửa | một ngửa, một úp | giữ nguyên |
| cùng ngửa | cùng úp | giảm $2$ |

![Hình 3. Ba loại nước đi, lúc trước và lúc sau.](figs/03-vi.svg)

Vậy mỗi nước đi làm số cốc ngửa tăng hoặc giảm một số chẵn, hoặc để nguyên. Lúc đầu số ấy là $0$, một số chẵn. Sau nước thứ nhất, số cốc ngửa chẵn, sau nước thứ hai cũng chẵn, sau nước thứ một nghìn vẫn chẵn. Còn $7$ là số lẻ.

![Hình 4. Các số từ 0 đến 7 như những phiến đá để bước qua suối. Mỗi bước nhảy dài đúng hai phiến, nên từ 0 không bao giờ đến được 7.](figs/04-vi.svg)

Một điều mà không nước đi hợp lệ nào làm thay đổi được gọi là một **bất biến**. Ở đây, bất biến là **tính chẵn lẻ** của số cốc ngửa, tức là số ấy chẵn hay lẻ. Lật nhanh hay chậm, bắt đầu từ đầu nào, đều chẳng thay đổi được điều ấy. Khi sáu chiếc đã ngửa, Oliver chỉ còn thiếu một chiếc, nhưng hai bàn tay không đem về cho cậu chiếc ấy được.

::: {.verse}
**Giấc ngủ của những chiếc cốc**

| Hai người ngủ, dậy cả đôi,
| Hai người đang thức, ngủ rồi cả hai.
| Một người thức, một ngủ dài,
| Đổi vai cho bạn, chẳng ai thêm phần.
| Từng đôi tăng giảm bao lần,
| Lên hai, lên bốn, chẳng cần số ba.
| Sáu người dậy, bảy còn xa,
| Nghìn lần lật cốc vẫn là chẵn thôi.
:::

## Chiếc cốc chẳng ai bận tâm

Thế thì người giữ cốc làm cách nào? Hai bàn tay ông không hề gian lận. Lúc ông bắt đầu, đã có sẵn một chiếc cốc ngửa, và $1$ là số lẻ. Từ $1$, hai bàn tay đi lên $3$, lên $5$, lên $7$. Ông theo đúng luật như mọi người, nhưng ông xuất phát trên những phiến đá khác.

Với ba chiếc cốc thì nhìn rõ nhất. Ba chiếc có thể đứng theo tám cách khác nhau, mỗi cách là một trạng thái. Nếu một nước đi đưa trạng thái này sang trạng thái kia, hãy vẽ một đoạn thẳng nối chúng lại.

![Hình 5. Cả tám trạng thái của ba chiếc cốc, N là ngửa, U là úp. Các đoạn thẳng là các nước đi. Bản đồ có hai phần, và không đoạn thẳng nào nối hai phần với nhau.](figs/05-vi.svg)

Bên trái là các trạng thái có số cốc ngửa chẵn, bên phải là các trạng thái có số cốc ngửa lẻ. Trong mỗi phần, từ trạng thái nào cũng đến được mọi trạng thái khác, ở đây thậm chí chỉ cần một nước. Giữa hai phần thì chẳng có gì. Vậy câu "chỉ khác có một chiếc cốc" là hoàn toàn đúng, và chính chiếc cốc ấy đặt ông vào nửa bên phải của bản đồ.

## Những cái bắt tay

Cách đếm này dùng được cả ở những nơi chẳng ai bày cốc. Ở cửa phòng có năm người khách. Ada bắt tay Ben, Cleo và Dan, còn Ben bắt tay cả Cleo. Emil chẳng bắt tay ai. Hỏi từng người đã bắt tay mấy lần thì được $3;2;2;1;0$. Trong đó có hai số lẻ. Liệu có khi nào đúng ba người, hoặc đúng một người, bắt tay một số lẻ lần không?

Hãy tưởng tượng mỗi người khách cầm một chiếc cốc đang úp. Ai bắt tay thì lật cốc của mình. Cốc ngửa nghĩa là "đến lúc này, số lần bắt tay của tôi là lẻ". Nhưng bắt tay bao giờ cũng cần hai người, nên mỗi lần bắt tay có đúng hai chiếc cốc bị lật.

![Hình 6. Bốn lần bắt tay giữa năm người khách, vẽ thành các đoạn thẳng. Cạnh mỗi người là số lần bắt tay. Hai chiếc cốc ngửa, ghi chữ N, là của Ada và Dan.](figs/06-vi.svg)

Đó chính là trò chơi của chúng ta. Số cốc ngửa bắt đầu từ $0$ và luôn là số chẵn. Vậy trong mọi buổi gặp mặt trên đời, số khách đã bắt tay một số lẻ lần bao giờ cũng chẵn. Đến muộn hay bắt tay nhau hai lần cũng không thay đổi được điều ấy.

## Khi số đếm chẳng có gì để nói

Bây giờ ta sửa luật một chút. Mỗi nước đi lật đúng *ba* chiếc cốc. Oliver chờ nghe thêm một lần "không bao giờ", vì câu trả lời lần trước đẹp quá. Vậy hãy xét lại các loại nước đi.

| Số cốc từ úp thành ngửa | Số cốc từ ngửa thành úp | Số cốc ngửa |
|---:|---:|---|
| $3$ | $0$ | tăng $3$ |
| $2$ | $1$ | tăng $1$ |
| $1$ | $2$ | giảm $1$ |
| $0$ | $3$ | giảm $3$ |

Lần này mỗi nước đi làm số cốc ngửa tăng hoặc giảm một số lẻ. Số ấy lần lượt chẵn, lẻ, rồi lại chẵn. Tính chẵn lẻ không đứng yên, và sau một số lẻ nước thì bảy chiếc cùng ngửa không bị cấm. Như thế chưa phải là chứng minh rằng làm được. Vẫn phải làm thật. Một nước cho ba chiếc ngửa, sau hai nước thì số cốc ngửa chẵn, nên cần ít nhất ba nước. Ba nước là đủ: lật $1;2;3$, rồi $1;4;5$, rồi $1;6;7$. Chiếc thứ nhất bị lật ba lần, mỗi chiếc khác một lần.

![Hình 7. Bảy chiếc cốc, mỗi nước lật ba chiếc. Sau ba nước, tất cả đều ngửa.](figs/07-vi.svg)

Vậy tính chẵn lẻ vẫn cho biết đôi điều về số nước đi. Với tám chiếc cốc, số nước đi phải chẵn. Hai nước chỉ lật được nhiều nhất sáu chiếc, chưa đủ, nên tám chiếc cần ít nhất bốn nước. Bốn nước là đủ: $1;2;3$, rồi $1;2;4$, rồi $1;2;5$, rồi $6;7;8$.

Làm sao nhận ra loại bài toán này? Ta đếm một thứ gì đó, và mỗi nước đi làm số đếm tăng hoặc giảm một số chẵn. Khi ấy chỉ cần hỏi hai câu: lúc đầu số đếm có chẵn không, và ở đích số đếm có chẵn không?

## Con đường đã đi

Alice ghim lên tường chiếc bảng có ba loại nước đi. Người giữ cốc đọc xong thì thở dài. Ông bảo mình đã sống nhờ trò này mười một năm, bây giờ lại phải học một trò khác. Nhưng nghe giọng ông thì giống một người đã chờ khách rất lâu, và cuối cùng khách đã đến.

![Hình 8. Từ một chiếc cốc thừa ra đến một bất biến, rồi đến hai nơi: nơi bất biến giúp được và nơi bất biến im lặng.](figs/08-vi.svg)

::: {.verse}
**Chiếc cuối cùng**

| Sáu anh đứng, một anh chờ,
| Tưởng gần lắm, hóa ra bờ còn xa.
| Ban đầu một chiếc ngửa ra,
| Ba lần lật nữa, thế là đủ hàng.
| Úp từ đầu cả bảy chàng,
| Hai tay lật mãi chẳng sang được bờ.
:::

Khi ông cất chiếc cốc cuối cùng, dưới cốc có một con thằn lằn đỏ. Rồi một con vàng chui ra từ sau ấm trà, hai con gặp nhau cạnh lọ đường, và lúc chia tay thì cả hai đều màu xanh lam. Ông bảo trong chiếc hộp kính dưới gầm bàn còn nhiều con nữa. Nếu chúng cứ gặp nhau như thế, liệu có ngày tất cả cùng một màu không?

## Bí mật toán học

> **Nếu mỗi nước đi làm một số đếm tăng hoặc giảm một số chẵn, hoặc để nguyên, thì số đếm ấy mãi mãi chẵn hoặc mãi mãi lẻ. Vì vậy, từ một số chẵn không bao giờ đến được một số lẻ.**

Gọi $u$ là số cốc ngửa trước nước đi. Giả sử trong hai chiếc sắp lật có $k$ chiếc đang ngửa, với $k$ là $0$, $1$ hoặc $2$. Sau nước đi, $k$ chiếc này úp xuống, còn $2-k$ chiếc kia ngửa lên:

$$
u_{\text{mới}}=u-k+(2-k)=u+2-2k
$$

Công thức này đọc như sau: lấy số cũ cộng thêm $2-2k$, tức là thêm $2$, thêm $0$ hoặc bớt $2$. Vì vậy tính chẵn lẻ không đổi. Với ba bàn tay, cũng phép tính ấy cho $u+3-2k$, và tính chẵn lẻ đổi sau mỗi nước.

Câu trong khung chỉ nói về chữ "không bao giờ". Nếu cả hai số đếm đều chẵn thì vẫn phải đi tìm các nước đi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tính chẵn lẻ là bất biến | Những phiến đá, mỗi bước nhảy dài hai phiến | Chứng tỏ bảy chiếc cốc không bao giờ cùng ngửa |
| Các loại nước đi | Hai người ngủ, hai người thức, hoặc mỗi loại một người | Kiểm tra mọi nước đi mà không cần chơi |
| Điểm xuất phát quyết định | Một chiếc cốc đã ngửa từ trước | Hiểu vì sao cùng một luật mà lúc được, lúc không |
| Mỗi cái bắt tay có hai người | Những người khách cầm cốc | Số khách đã bắt tay một số lẻ lần bao giờ cũng chẵn |

## Thử nghĩ xem

1. Năm chiếc cốc đang úp, và mỗi nước đi lật đúng bốn chiếc. Cuối cùng cả năm chiếc có thể cùng ngửa không? Còn sáu chiếc cốc, mỗi nước lật bốn chiếc thì sao?
2. Mười chiếc cốc đứng thành hàng, xen kẽ một ngửa, một úp, bắt đầu bằng một chiếc ngửa. Mỗi nước đi lật hai chiếc. Có thể làm cho cả mười chiếc cùng ngửa không? Có thể làm cho cả mười chiếc cùng úp không?
3. Một buổi gặp mặt có bảy người khách. Ai cũng nói mình đã bắt tay đúng ba lần. Bạn nghĩ gì về điều đó?

::: {.answers}
**Lời giải.**

1. Năm chiếc: không thể. Nếu trong bốn chiếc sắp lật có $k$ chiếc đang ngửa thì số cốc ngửa thay đổi $4-2k$, một số chẵn, mà $5$ là số lẻ. Sáu chiếc: có thể, trong ba nước. Lật $1;2;3;4$, rồi $1;2;3;5$, rồi $1;2;3;6$. Ba chiếc đầu bị lật ba lần, mỗi chiếc còn lại một lần.
2. Cả hai đều không thể. Lúc đầu có năm chiếc ngửa, và $5$ là số lẻ. Hai cái đích $10$ và $0$ đều chẵn.
3. Có người đã đếm nhầm. Nếu ai cũng nói đúng thì có bảy số lẻ, tức là có đúng bảy khách đã bắt tay một số lẻ lần. Mà số khách ấy bao giờ cũng phải chẵn.
:::

## Ghi chú lịch sử

**Một triết gia nói về những chiếc cốc.** Vào thế kỷ thứ nhất, nhà văn La Mã Seneca viết thư cho bạn là Lucilius, bàn về những trò chơi chữ nghe cứ như một chứng minh. Ông so sánh chúng với cốc và xúc xắc của người làm trò, những thứ làm ông thích thú chính vì mánh khóe. Rồi ông viết tiếp: hễ có người chỉ cho ông biết trò ấy làm thế nào thì ông hết hứng thú. Vậy là gần hai nghìn năm trước đã có người làm trò với những chiếc cốc. Với trò chơi của chúng ta thì có thể nghĩ ngược lại. Trò khéo tay thì ở đâu cũng có. Còn trò của ta chỉ đáng kể thành chuyện khi có người chỉ ra vì sao không ai làm được.

*Nguồn: Seneca, Moral Letters to Lucilius, thư 45, bản dịch tiếng Anh của Richard M. Gummere, en.wikisource.org.*
