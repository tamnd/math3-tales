---
title: Sơn những cây cầu
form: 2
quote: "Cầu nào trong thị trấn này chân tôi cũng thuộc. Còn cầu thang hải đăng thì mũi tôi thuộc."
by: "Ông đưa thư"
---

Sương mù đã ở lại ba ngày. Tối thứ hai, ông đưa thư đứng trước cửa nhà bác thợ sơn với một túi đầy thư và một chiếc dép ướt, và ông có một đề nghị. Giá mà các cây cầu có màu thì chỉ cần bốn chữ là chỉ được đường cho ông ra hải đăng: đỏ, xanh, đỏ, trắng. Ông chẳng cần nhìn thấy hòn đảo nào. Ông chỉ cần thấy cái ở ngay trước mũi mình.

Cách ấy chỉ dùng được nếu không bao giờ có chỗ phải phân vân. Nếu ở một đảo có hai cây cầu đỏ thì chữ "đỏ" chẳng giúp được gì. Vậy hai cây cầu gặp nhau ở một đảo phải khác màu nhau. Hai cây cầu không gặp nhau thì cứ việc giống nhau.

Đảo chợ có bảy cây cầu, không đảo nào có nhiều hơn, nên riêng ở đó bác thợ sơn đã cần bảy màu. Cô bán hàng rốt cuộc cũng bán được thùng tím, đúng giá, kèm thêm một thùng xanh lá. Nhưng thị trấn còn nhiều cầu và nhiều đảo khác. Bảy thùng có đủ cho tất cả không, hay sẽ có lúc bác đứng trong sương mù trên một cây cầu nào đó mà cần thùng thứ tám?

![Hình 1. Sương mù trên một hòn đảo. Ông đưa thư muốn đi cây cầu đỏ, và chỉ có một cây như thế.](figs/01-vi.svg)

## Một kiểu sơn khác

Từ trước đến nay bác thợ sơn vẫn sơn đảo, và hai đảo có cầu nối thì phải khác màu. Bây giờ bác sơn cầu. Người ta gọi đó là **tô màu cạnh**, và số thùng ít nhất cần dùng được viết là $\chi'$, có thêm một dấu phẩy nhỏ, để không ai nhầm với $\chi$ của các đảo.

Hai con số ấy có thể cách nhau rất xa. Oliver xem mấy bản đồ nhỏ và ghi lại cả hai.

| Bản đồ | Số thùng cho đảo, $\chi$ | Số thùng cho cầu, $\chi'$ |
|---|---|---|
| Đảo chợ và bảy đảo cuối đường | $2$ | $7$ |
| Bốn đảo nối hết với nhau | $4$ | $3$ |
| Một vòng bốn đảo | $2$ | $2$ |
| Một vòng ba đảo | $3$ | $3$ |

Ở dòng đầu, mọi cây cầu đều gặp nhau ở chợ, nên không có hai cây nào được giống nhau. Ở dòng thứ hai, sáu cây cầu đi thành từng cặp. Hai cây cầu không chạm nhau thì cùng màu, và có ba cặp như thế. Ba thùng cũng là số phải có, vì ở mỗi đảo có ba cây cầu gặp nhau.

![Hình 2. Bốn đảo nối hết với nhau. Bên trái sơn đảo, bên phải sơn cầu.](figs/02-vi.svg)

Nếu mỗi đảo có nhiều nhất $\Delta$ cây cầu, và có đảo đúng $\Delta$ cây, thì cần ít nhất $\Delta$ thùng. Đó là một nửa câu trả lời. Vòng ba đảo cho thấy không phải lúc nào $\Delta$ cũng đủ. Ở đó mỗi đảo có hai cây cầu, nhưng cây cầu nào cũng chạm cả hai cây kia, nên phải có ba thùng.

Vậy bao nhiêu thùng thì chắc chắn đủ? Oliver thuộc quy tắc của mình ở 13.2, lấy thùng đầu tiên còn dùng được. Một cây cầu có hai đầu. Ở mỗi đầu có nhiều nhất $\Delta-1$ cây cầu khác, nên có nhiều nhất $2\Delta-2$ thùng bị chặn, và $2\Delta-1$ thùng thì luôn luôn đủ. Với thị trấn có đảo chợ thì đó là $13$. "Mười ba!" bác thợ sơn kêu lên, rồi ngồi phịch xuống thùng thứ bảy.

Sự thật thì tốt hơn thế nhiều. Năm 1964 Vadim Vizing chứng minh rằng **không bao giờ cần quá $\Delta+1$ thùng**, nếu giữa hai đảo có nhiều nhất một cây cầu. Điều này ta tạm tin. Vậy thị trấn cần bảy hoặc tám thùng, và chỉ còn đúng một thùng chưa chắc.

Với thị trấn này thì còn một tin vui nữa. Các đảo ở đây sơn được bằng hai màu đỏ và trắng, sao cho cây cầu nào cũng nối một đảo đỏ với một đảo trắng. Với những bản đồ như thế, năm 1916 Dénes Kőnig đã chứng minh rằng $\Delta$ thùng là đủ. Điều này ta cũng tạm tin, nhưng có thể nhìn thấy nó ở bãi cỏ. Hãy sơn chín lối đi từ nhà đến giếng như sau:

| | Giếng 1 | Giếng 2 | Giếng 3 |
|---|---|---|---|
| Nhà A | đỏ | trắng | xanh |
| Nhà C | trắng | xanh | đỏ |
| Nhà E | xanh | đỏ | trắng |

Ở mỗi dòng và mỗi cột, mỗi màu có mặt đúng một lần, nên ba thùng là đủ cho những lối đi gặp nhau ba lối một. Còn thị trấn có đảo chợ thì cần đúng bảy thùng. Ông đưa thư vui vẻ về nhà, chân đi đủ hai chiếc dép.

## Tám đội và một tuần

Sáng hôm sau, ông chủ nhiệm câu lạc bộ chèo thuyền đứng ở bậc cửa. Câu lạc bộ nghe nói ở đây có người biết xếp mọi thứ thành nhóm. Tám đội muốn đua với nhau, đội nào cũng gặp mỗi đội khác đúng một lần, và không đội nào đua quá một lần trong ngày. Thuyền của trọng tài chỉ thuê được một tuần. Bảy ngày có đủ không?

Alice vẽ tám hòn đảo rồi nối hết với nhau. Mỗi cuộc đua là một cây cầu giữa hai đội. Mỗi ngày là một màu, vì hai cuộc đua trong cùng một ngày không được có chung đội nào. Vậy câu lạc bộ đang hỏi về một cách tô màu cạnh. Mỗi đội có bảy cuộc đua, nên tất cả có $8\cdot7:2=28$ cuộc, vì cuộc nào cũng thuộc về hai đội. Mỗi ngày có nhiều nhất bốn cuộc. Thế là cần ít nhất $28:4=7$ ngày, và nếu chỉ có bảy ngày thì ngày nào thuyền nào cũng phải xuống nước.

Oliver bắt tay vào ngay. Năm ngày đầu trôi chảy, ngày nào cũng có bốn cuộc.

| Ngày | Các cuộc đua |
|---|---|
| 1 | 1-4, 2-5, 3-7, 6-8 |
| 2 | 1-5, 2-6, 3-8, 4-7 |
| 3 | 1-6, 2-7, 3-4, 5-8 |
| 4 | 1-7, 2-8, 3-5, 4-6 |
| 5 | 1-8, 2-4, 3-6, 5-7 |

Còn lại tám cuộc cho hai ngày, mà mỗi ngày xếp được bốn cuộc. Trông có vẻ ổn. Nhưng đội 1 còn phải gặp đội 2 và đội 3, và đội 2 còn phải gặp đội 3. Đó là ba cuộc đua mà không có hai cuộc nào diễn ra được trong cùng một ngày. Vậy Oliver cần thêm ba ngày chứ hai ngày không đủ, và cậu ngồi đó với một tuần lễ tám ngày.

![Hình 3. Những cuộc đua Oliver còn lại sau năm ngày, gồm một vòng ba và một vòng năm. Với vòng lẻ thì hai màu không đủ.](figs/03-vi.svg)

Giáo sư Abel nhìn hình vẽ và chỉ hỏi một câu: "Trong năm ngày đầu, cháu muốn làm lại ngày nào?" Chẳng cách nào nhìn ra được. Chỗ hỏng nằm ở cả bản kế hoạch.

## Cái đĩa bánh

Alice vào bếp lấy cái đĩa bánh bằng thủy tinh xoay được. Cô đặt bảy cái chén lên mép đĩa, cách đều nhau, cho các đội từ 1 đến 7, còn ấm trà thì đặt ở giữa. Ấm trà là đội 8. Dưới lớp thủy tinh, trên mặt bàn, có bốn dải giấy cho biết ai đua với ai. Ấm trà đua với cái chén ở trên cùng. Sáu cái chén kia đua thẳng sang ngang, thành ba cặp.

Rồi cô xoay cái đĩa đi một chỗ. Các dải giấy đứng yên, còn chén thì chuyển chỗ. Thế là có ngày tiếp theo.

| Ngày | Ấm trà | Thẳng sang ngang |
|---|---|---|
| 1 | 8-1 | 2-7, 3-6, 4-5 |
| 2 | 8-2 | 3-1, 4-7, 5-6 |
| 3 | 8-3 | 4-2, 5-1, 6-7 |
| 4 | 8-4 | 5-3, 6-2, 7-1 |
| 5 | 8-5 | 6-4, 7-3, 1-2 |
| 6 | 8-6 | 7-5, 1-4, 2-3 |
| 7 | 8-7 | 1-6, 2-5, 3-4 |

![Hình 4. Cái đĩa bánh ở ngày thứ nhất và ngày thứ hai. Các cặp ngang đứng yên, còn chén chuyển đi một chỗ.](figs/04-vi.svg)

Ngày nào đội nào cũng đua đúng một lần, điều đó nhìn các dải giấy là thấy. Nhưng có phải cặp nào cũng gặp nhau không? Ấm trà gặp đủ mọi chén, vì chén nào cũng có một lần đứng trên cùng. Với hai cái chén, hãy đếm số bước từ chén này sang chén kia dọc theo mép đĩa, theo phía ngắn hơn. Có $1$, $2$ hoặc $3$ bước, và ứng với mỗi số có bảy cặp. Bây giờ nhìn ba dải giấy. Từ 2 đến 7 là hai bước, từ 3 đến 6 là ba bước, từ 4 đến 5 là một bước. Vậy mỗi khoảng cách có đúng một dải giấy. Khi đĩa xoay thì khoảng cách không đổi, và trong bảy ngày, mỗi dải giấy đi qua đủ bảy cặp có khoảng cách của nó. Thế là $3\cdot7=21$ cuộc đua, cộng với bảy cuộc của ấm trà thành $28$.

Chỉ cần số chén trên mép đĩa là số lẻ. Vậy cái đĩa dùng được cho mọi số chẵn $n$ đội, và cần $n-1$ ngày.

::: {.verse}
**Cái đĩa bánh**

| Ấm trà ngồi ở giữa,
| Bảy chén đứng dàn hàng.
| Chén trên cùng gặp ấm,
| Sáu chén kia gặp ngang.
|
| Xoay đĩa đi một chỗ,
| Cặp nào cũng mới thay.
| Ai cũng gặp ai đủ,
| Vừa trọn trong bảy ngày.
:::

## Khi có một đội ở lại trên bờ

Nếu số đội là số lẻ thì sao? Hãy lấy năm đội. Có $5\cdot4:2=10$ cuộc đua. Mỗi ngày nhiều nhất được hai cuộc, vì hai cuộc cần bốn đội, còn đội thứ năm chẳng còn ai để gặp. Vậy cần ít nhất $10:2=5$ ngày, tuy không đội nào có quá bốn cuộc. Ở đây $\Delta$ là bốn mà câu trả lời là năm, giống như ở vòng ba đảo. Cái thùng mà Vizing cộng thêm có lúc phải dùng đến thật.

Năm ngày cũng là đủ. Đặt năm cái chén lên đĩa và để ấm trà trong tủ. Chén ở trên cùng được nghỉ một ngày. Trong năm ngày, chén nào cũng lên trên cùng một lần.

![Hình 5. Năm đội, năm ngày. Đội ở trên cùng nghỉ, các đội khác đua thẳng sang ngang.](figs/05-vi.svg)

Nhiều câu lạc bộ trên thế giới xếp lịch theo cách này, cho cờ vua, bóng đá và bóng bàn. Nếu một hôm có đội bị ốm phải bỏ cuộc thì ta lấy chén của đội ấy ra khỏi đĩa, và ai đáng lẽ gặp đội ấy thì được nghỉ một ngày.

## Con đường đã đi

![Hình 6. Từ những cây cầu trong sương mù đến cái đĩa bánh.](figs/06-vi.svg)

Chủ nhật, cuộc đua cuối cùng kết thúc, sương mù đã tan, và bác thợ sơn đi rửa chổi, tất cả bảy cây. Rồi bác dúi một cây vào tay bạn. Trong sổ của bác có một bản đồ tám đảo mà chỉ cần hai thùng là đủ. Bác đánh cuộc rằng bạn có thể sơn nó theo quy tắc lấy thùng đầu tiên còn dùng được, mà sơn vụng đến mức phải mở bốn thùng. Bạn phải đi qua các đảo theo thứ tự nào?

## Bí mật toán học

> **Tô màu cạnh:** mỗi cạnh của đồ thị nhận một màu, và hai cạnh có chung một đỉnh nhận hai màu khác nhau. Số màu ít nhất là $\chi'(G)$.
>
> **Chặn dưới và chặn trên:** cho $\Delta$ là bậc lớn nhất, và $\Delta\ge1$. Khi đó $\chi'(G)\ge\Delta$, và cách lấy màu đầu tiên dùng được không bao giờ cần quá $2\Delta-1$ màu.
>
> **Định lý Vizing (tạm tin):** nếu $G$ là đơn đồ thị thì
>
> $$\Delta\le\chi'(G)\le\Delta+1$$
>
> **Định lý Kőnig (tạm tin):** nếu $G$ là đồ thị hai phía thì $\chi'(G)=\Delta$.
>
> **Ai cũng gặp nhau:** với $n$ chẵn ta có $\chi'(K_n)=n-1$, nhờ cái đĩa xoay. Với $n\ge3$ lẻ ta có $\chi'(K_n)=n$, vì mỗi ngày có nhiều nhất $\tfrac{n-1}2$ trong số $\tfrac{n(n-1)}2$ cuộc đua.

Với cái đĩa cho $n$ chẵn, nếu luôn đi vòng qua phía trên thì các dải giấy có độ dài $2;4;6;\dots;n-2$. Mép đĩa có $n-1$ chỗ, là số lẻ. Nếu một độ dài vượt quá nửa số ấy thì đi vòng phía bên kia ngắn hơn, và độ dài mới là số lẻ. Vậy mỗi khoảng cách từ $1$ đến $\tfrac{n-2}2$ có mặt đúng một lần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sơn cầu | Ông đưa thư trong sương mù | Hai cây gặp nhau ở đâu thì khác màu ở đó |
| Ít nhất $\Delta$ | Bảy cây cầu ở chợ | Liếc qua là có chặn dưới |
| $\Delta$ hoặc $\Delta+1$ | Chỉ một thùng chưa chắc | Gần như biết câu trả lời trước khi sơn |
| Mỗi màu là một ngày | Những con thuyền không chạm nhau | Xếp lịch thi đấu, trò chơi, buổi nói chuyện |
| Xoay thay vì dò | Cái đĩa bánh | Mỗi cặp gặp một lần, không phí ngày nào |
| Số lẻ | Một đội trên bờ | Số ngày hơn số cuộc của mỗi đội là một |

## Thử nghĩ xem

1. Hãy dùng cái đĩa xếp lịch cho bốn đội, gồm ba chén và một ấm trà. Mất mấy ngày?
2. Giả sử thị trấn còn có một đảo với chín cây cầu, không đảo nào nhiều hơn, và mọi đảo vẫn sơn được bằng đỏ và trắng. Bây giờ cần mấy thùng để sơn cầu?
3. Chín đội, đội nào cũng gặp nhau một lần, mỗi đội đua nhiều nhất một lần trong ngày. Có bao nhiêu cuộc đua, và cần mấy ngày?

::: {.answers}
**Lời giải.** 1. Ba ngày: 4-1 và 2-3, rồi 4-2 và 3-1, rồi 4-3 và 1-2. Đó cũng là cách sơn sáu cây cầu ở Hình 2. 2. Chín thùng. Ít nhất là chín vì đảo ấy, và chín thùng là đủ theo định lý Kőnig. 3. Có $9\cdot8:2=36$ cuộc đua. Mỗi ngày nhiều nhất bốn cuộc, vì có một đội ở lại trên bờ. Vậy cần ít nhất $36:4=9$ ngày, và với chín cái chén trên đĩa thì chín ngày là đủ.
:::

## Ghi chú lịch sử

**Dây điện có màu.** Năm 1949 Claude Shannon viết về một chuyện rất thực tế. Trong các thiết bị điện, ở mỗi điểm nối có nhiều dây gặp nhau, và người thợ không được nhầm dây. Vì thế những dây cùng đi vào một điểm phải khác màu nhau. Nhiều nhất thì cần mấy màu, nếu giữa hai điểm cũng có thể có vài sợi dây? Shannon tìm ra rằng nếu ở mỗi điểm có nhiều nhất $m$ sợi dây thì không bao giờ cần quá một lần rưỡi $m$ màu. Năm 1964 Vadim Vizing viết bằng tiếng Nga câu trả lời chặt hơn cho trường hợp không có dây đôi, là $\Delta$ hoặc $\Delta+1$. Ram Prakash Gupta cũng tìm ra điều đó một cách độc lập.

*Nguồn: B. Toft và R. Wilson, "A brief history of edge-colorings", Discrete Mathematics Letters 6 (2021), tr. 38-46.*

**Mười lăm cô bé đi dạo.** Thomas Kirkman làm mục sư ở một xứ đạo thuộc vùng Lancashire suốt năm mươi hai năm và làm toán lúc rảnh. Năm 1850 ông gửi một câu đố lên tờ "Lady's and Gentleman's Diary". Mười lăm nữ sinh đi dạo bảy ngày liền, mỗi ngày xếp thành năm hàng, mỗi hàng ba người. Không có hai cô nào được đi chung hàng hai lần. Câu hỏi ấy cùng loại với chuyện các đội chèo thuyền, chỉ khác là nhóm ba người. Xếp được thật, và câu đố trở nên nổi tiếng hơn hẳn mọi điều khác mà Kirkman tìm ra.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Thomas Penyngton Kirkman", MacTutor.*
