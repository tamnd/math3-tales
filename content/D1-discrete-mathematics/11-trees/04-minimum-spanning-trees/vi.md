---
title: Lúc nào cũng chọn sợi rẻ nhất
form: 2
quote: "Tôi là sợi cáp rẻ nhất, và ở đây ai cũng nhắc cho tôi nhớ điều đó."
by: "Sợi cáp từ Dun đến Eld"
---

Trên đảo Gor, một chiếc bánh dừa giá sáu đồng, và bà hàng bánh nhận ba loại xu: xu một đồng, xu ba đồng và xu bốn đồng. Ai trả bằng ít xu thì được một nụ cười. Oliver muốn có nụ cười ấy. Cậu đặt xuống chiếc xu lớn nhất còn vừa, tức xu bốn. Còn thiếu hai đồng, chiếc xu lớn nhất còn vừa là xu một, rồi lại một xu một nữa. Thế là ba chiếc xu. Bà hàng nhìn mà không cười, vì chỉ cần hai chiếc xu ba là đủ.

Quy tắc "lúc nào cũng lấy cái tốt nhất trước mắt" đã hại cậu. Người cư xử như thế bị gọi là **tham lam**, và một quy tắc như thế cũng gọi là quy tắc tham lam.

![Hình 1. Sáu đồng cho một chiếc bánh. Hàng trên là cách tham lam với ba chiếc xu, hàng dưới là cách dùng hai chiếc.](figs/01-vi.svg)

Cậu sang Gor là vì một tờ hóa đơn. Bà Dallisk đã treo xong cáp điện dưới các chiếc cầu, và hóa đơn của bà nằm trong một phong bì dán kín trên bàn của bảy ông trưởng đảo. Ông trưởng đảo Dun chưa chịu mở. Trước hết ông muốn biết hóa đơn *có thể* nhỏ đến mức nào. Nếu có tấm lưới rẻ hơn thì việc gì phải trả tiền cho tấm này.

## Bảng giá

Cáp treo dưới cầu, nên cầu dài thì cáp cũng dài. Mỗi trăm mét cáp giá một đồng. Đây là giá cho mười một chiếc cầu.

| Cầu | D-E | B-E | B-D | F-G | C-F | C-G | A-B | E-F | A-D | B-C | C-E |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Giá (đồng) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

Như thế, mỗi nét của đồ thị bây giờ còn mang một con số. Thứ ta tìm là một tấm lưới cáp cho mọi đảo đều sáng: một cây chỉ dùng các chiếc cầu này và tới đủ bảy đảo, nói cách khác là một cây khung. Với mỗi tấm lưới như vậy có thể cộng các giá lại. Tấm lưới có tổng nhỏ nhất gọi là **cây khung nhỏ nhất**.

![Hình 2. Bảy hòn đảo và mười một chiếc cầu, kèm giá của từng sợi cáp.](figs/02-vi.svg)

Dưới mười một chiếc cầu này có $144$ tấm lưới khác nhau. (Ta sẽ đếm chúng trong truyện 11.7.) Có thể ngồi tính tay giá từng tấm, nhưng chỉ cần thêm vài đảo nữa là đã có hàng nghìn tấm. Oliver chỉ biết một quy tắc để mua nhanh, mà cậu vẫn còn ngượng vì nó. Cậu vẫn thử: *lúc nào cũng lấy sợi rẻ nhất, trừ khi nó khép một vòng.* Sợi khép vòng thì dù rẻ đến mấy cũng chẳng đem ánh sáng đến cho ai.

| Giá | Sợi cáp | Quyết định | Các nhóm đã dính với nhau |
|---:|---|---|---|
| 2 | D đến E | lấy | DE |
| 3 | B đến E | lấy | BDE |
| 4 | B đến D | bỏ, B và D đã cùng nhóm | BDE |
| 5 | F đến G | lấy | BDE, FG |
| 6 | C đến F | lấy | BDE, CFG |
| 7 | C đến G | bỏ, C và G đã cùng nhóm | BDE, CFG |
| 8 | A đến B | lấy | ABDE, CFG |
| 9 | E đến F | lấy | cả bảy đảo |

Các chiếc cầu giá 10, 11 và 12 không cần xem nữa, vì mọi đảo đã cùng một nhóm. Cậu lấy sáu sợi, hết $2+3+5+6+8+9=33$ đồng.

![Hình 3. Sáu lần mua của Oliver. Sợi mới màu cam. Hai sợi cậu bỏ qua, giá 4 và giá 7, là nét đứt.](figs/03-vi.svg)

Đây chắc chắn là một tấm lưới. Không thể có vòng, vì sợi nào sắp khép vòng thì bị bỏ. Và cuối cùng không thể còn hai nhóm. Các chiếc cầu nối liền mọi đảo, nên khi ấy phải có một chiếc cầu đi từ nhóm này sang nhóm khác, và đến lượt nó thì cậu đã lấy rồi.

Nhưng có phải tấm lưới *rẻ nhất* không? Với chiếc bánh, ngay bước đầu tiên đã sai, mà đến chiếc xu thứ ba cậu mới nhận ra. Biết đâu sợi cáp giá hai đồng cũng là một chiếc xu bốn như thế.

## Đường biên

Alice vạch trên bản đồ một đường sao cho vài đảo nằm một bên, các đảo còn lại nằm bên kia. Cô gọi đường ấy là **đường biên**. Vạch đường biên nào cũng vậy, tấm lưới *nào* cũng phải vượt qua nó ở đâu đó, nếu không thì một bên sẽ tối.

Hãy lấy đường biên quanh Cal, Fyr và Gor. Có ba chiếc cầu bắc qua: Eld đến Fyr giá 9, Bor đến Cal giá 11, Cal đến Eld giá 12. Giả sử có người mang đến một tấm lưới không dùng chiếc rẻ nhất trong ba chiếc, mà dùng chẳng hạn chiếc từ Cal đến Eld. Đó là tấm lưới của Oliver, chỉ thay E-F bằng C-E, và giá là $33-9+12=36$. Bây giờ Alice treo thêm sợi cáp từ Eld đến Fyr.

![Hình 4. Đường biên quanh C, F và G. Bên trái là tấm lưới giá 36. Ở giữa, sợi E đến F được treo thêm, và vòng E, F, C vượt đường biên hai lần. Bên phải, sợi C đến E đã được gỡ.](figs/04-vi.svg)

Trên một cây, thêm một sợi thì bao giờ cũng khép một vòng, vì giữa hai đầu của sợi ấy đã có sẵn một lối đi. Ở đây vòng ấy là Eld, Fyr, Cal rồi về Eld. Hãy đi dọc theo nó. Từ Eld sang Fyr, bạn vượt đường biên, mà cuối cùng bạn phải về lại chỗ cũ, nên phải vượt thêm một lần nữa, qua chiếc cầu khác. Chiếc ấy là Cal đến Eld. Sợi cáp của nó nằm trên vòng, nên gỡ đi mà không đảo nào mất điện. Cái còn lại vẫn là một tấm lưới, và rẻ hơn $12-9=3$ đồng.

Với đường biên nào và tấm lưới nào cũng làm được như thế. Vòng đã vượt đường biên thì phải vượt trở lại. Nếu một tấm lưới không dùng chiếc cầu rẻ nhất qua một đường biên, ta treo thêm sợi ấy rồi gỡ một sợi khác cũng qua đường biên, mà giá không rẻ hơn. Tấm lưới không đắt lên. Do đó **với mỗi đường biên, chiếc cầu rẻ nhất bắc qua nó nằm trong một tấm lưới rẻ nhất nào đó**.

Bây giờ quay lại chuyện mua cáp của Oliver. Ta lấy một tấm lưới rẻ nhất, tấm nào cũng được, đặt bên cạnh cậu và gọi nó là **tấm lưới mẫu**. Lúc đầu cậu chưa có sợi nào, nên chẳng sợi nào của cậu thiếu trong tấm lưới mẫu. Ta sẽ thấy rằng có thể giữ được như thế đến cùng: sau mỗi lần mua, luôn có một tấm lưới mẫu chứa mọi sợi của cậu.

Hãy xem lần mua cuối làm ví dụ. Cậu đang có D-E, B-E, F-G, C-F và A-B, cả năm sợi đều nằm trong tấm lưới mẫu. Bây giờ cậu lấy sợi E đến F. Sợi này dẫn ra khỏi nhóm Cal, Fyr và Gor, nên ta vạch đường biên quanh nhóm ấy, như trong hình 4.

- Không sợi nào của cậu vượt đường biên này, vì nếu có thì nhóm đã lớn hơn.
- Cũng không có chiếc cầu nào rẻ hơn bắc qua đó. Những chiếc rẻ hơn cậu đều đã xem: có chiếc cậu đã lấy, còn những chiếc kia thì hai đầu đã nằm trong cùng một nhóm.

Như vậy E đến F là sợi rẻ nhất qua đường biên này. Nếu tấm lưới mẫu đã có nó thì tốt rồi. Còn nếu ở chỗ ấy tấm lưới mẫu có chẳng hạn sợi C đến E, ta đổi như lúc nãy: treo E đến F vào, gỡ một sợi vượt đường biên ra. Sợi bị gỡ không phải của Oliver, vì không sợi nào của cậu vượt đường biên. Tấm lưới mẫu không đắt lên, nên nó vẫn là một tấm lưới rẻ nhất, và nó lại có đủ các sợi của cậu.

Những lần mua khác cũng làm y như thế. Khi ấy đường biên chạy quanh một trong hai nhóm mà sợi mới nối lại. Sau lần mua cuối cùng, tấm lưới mẫu có đủ sáu sợi của Oliver. Lưới trên bảy đảo chỉ có sáu sợi, nên tấm lưới của cậu chính *là* tấm lưới mẫu, tức một tấm rẻ nhất.

Với chiếc bánh thì không có đường biên và cũng không có chuyện đổi: không thể rút một chiếc xu một ra rồi đặt xu ba vào, vì khi ấy tổng sẽ sai. Cùng một quy tắc tham lam mà chỗ này hỏng, chỗ kia lại đúng, nên lần nào cũng phải đi tìm lý do.

::: {.verse}
**Bốn, một, một**

| Bánh dừa đúng giá sáu đồng,
| Cậu đưa xu bốn, trong lòng vui thay.
| Thêm hai xu một trên tay.
| Xu ba, hai chiếc, trả ngay là vừa.
| Cáp thì khác chuyện bánh dừa:
| Cứ mua sợi rẻ, miễn chưa thành vòng.
:::

Để cho chắc, một cái máy đã cộng giá của cả 144 tấm lưới. Tổng nhỏ nhất là 33, chỉ gặp một lần, còn tấm đắt nhất giá 57. Phép cộng ấy không nói gì về những hòn đảo khác, còn lý do với đường biên thì ở đâu cũng đúng.

## Cũng tấm lưới ấy, từ một hòn đảo

Alice thích mua theo cách khác. Cô không ưa cảnh cáp của Oliver nằm rải rác nhiều nơi lâu như vậy. Cô bắt đầu từ một đảo, đảo Arn, và lúc nào cũng vạch đường biên quanh tất cả những gì đã dính với nhau. Rồi cô lấy chiếc cầu rẻ nhất bắc qua đó.

| Bên trong đường biên | Chiếc cầu rẻ nhất bắc qua | Giá |
|---|---|---:|
| A | A đến B | 8 |
| A, B | B đến E | 3 |
| A, B, E | D đến E | 2 |
| A, B, D, E | E đến F | 9 |
| A, B, D, E, F | F đến G | 5 |
| A, B, D, E, F, G | C đến F | 6 |

![Hình 5. Tấm lưới của Alice lớn dần từ A. Con số là giá của sợi mới, đường nét đứt là đường biên ngay trước đó.](figs/05-vi.svg)

Thứ tự khác hẳn, nhưng lý do vẫn như trước, và tấm lưới cũng vậy. Cách của Oliver có tên là **thuật toán Kruskal**, cách của Alice có tên là **thuật toán Prim**. Thuật toán là một trình tự gồm những bước rõ ràng và có lúc kết thúc.

Có nhất thiết phải ra cùng một tấm lưới không? Ở đây thì có. Mọi giá đều khác nhau, nên mỗi lần đổi qua đường biên, tấm lưới *rẻ hẳn đi*, và tấm nào không có đủ các sợi của Oliver thì không thể là tấm rẻ nhất. Nếu có hai giá bằng nhau thì có thể có nhiều tấm cùng thắng. Giả sử sợi từ Cal đến Gor cũng giá 6 như sợi từ Cal đến Fyr thì sẽ có hai tấm lưới giá 33.

Oliver còn một điều băn khoăn. Làm sao biết nhanh rằng hai đảo đã cùng nhóm? Với bảy đảo thì nhìn là thấy. Với một nghìn đảo, cậu sẽ cho mỗi đảo treo lá cờ của nhóm mình. Khi hai nhóm nhập làm một, nhóm nhỏ đổi sang cờ của nhóm lớn. Nhờ thế, đảo nào phải đổi cờ thì vào một nhóm lớn ít nhất gấp đôi nhóm cũ. Việc ấy xảy ra với mỗi đảo nhiều nhất chín lần, vì gấp đôi mười lần thì đã có $2^{10}=1024$ đảo.

## Điều tấm lưới không hứa

Tấm lưới có tổng nhỏ nhất thì tốt cho người trả tiền *toàn bộ*. Vì thế những người tính đường dây điện và ống nước mới cần đến nó. Với người đi bộ thì nó có thể là lựa chọn dở. Từ Cal sang Bor có một chiếc cầu dài 1100 mét. Nếu chỉ đi trên những chiếc cầu có cáp thì bạn phải qua Fyr và Eld, tức là $600+900+300=1800$ mét. Lối đi ngắn nhất là một câu hỏi khác, với một cách làm khác.

![Hình 6. Từ C đến B. Đi theo cáp thì xa, còn chiếc cầu thì gần hơn.](figs/06-vi.svg)

Rồi họ mở phong bì. Bà Dallisk viết *33 đồng*, bên dưới là sáu chiếc cầu, đúng sáu chiếc ấy. Ông trưởng đảo Dun hỏi bà đã tính thế nào. Bà có tính gì đâu. Bà vác cáp trên chính vai mình, bà bảo, nên bà luôn lấy cuộn nhẹ nhất trước, và bà cũng chẳng dại gì mà treo một sợi chỉ để nó chạy vòng quanh.

## Con đường đã đi

![Hình 7. Con đường của câu chuyện này.](figs/07-vi.svg)

::: {.verse}
**Đường biên**

| Vạch trên mặt biển đường biên,
| Lưới nào cũng phải nối liền hai bên.
| Cầu nào rẻ nhất, ghi tên,
| Đổi vào, giá lưới chẳng lên đồng nào.
:::

Hóa đơn đã trả xong. Sáng hôm sau, ở đâu đó một cầu chì nổ, và Gor tối. Gor nhận điện từ đảo nào, và đảo ấy lại nhận từ đảo nào? Giữa bao nhiêu hòn đảo, làm sao tìm ra chỗ hỏng mà không phải hỏi từng nơi một?

## Bí mật toán học

> Cho $G$ là một đồ thị liên thông, mỗi cạnh $e$ mang một số $w(e)$ gọi là **trọng số** của nó. Trọng số của một cây khung là tổng trọng số các cạnh của cây. **Cây khung nhỏ nhất** là cây khung có trọng số nhỏ nhất.
>
> Với một tập đỉnh $S$ không rỗng và không chứa mọi đỉnh, **lát cắt** của $S$ là tập các cạnh có một đầu trong $S$ và một đầu ngoài $S$.
>
> **Tính chất lát cắt.** Cho $F$ là một tập cạnh nằm trong một cây khung nhỏ nhất nào đó, và không cạnh nào của $F$ thuộc lát cắt của $S$. Nếu $e$ là một cạnh có trọng số nhỏ nhất trong lát cắt ấy thì $F$ cùng với $e$ cũng nằm trong một cây khung nhỏ nhất nào đó.
>
> **Thuật toán Kruskal.** Xét các cạnh theo trọng số tăng dần. Lấy một cạnh nếu nó không tạo chu trình với các cạnh đã lấy.
>
> **Thuật toán Prim.** Bắt đầu từ một đỉnh. Chừng nào còn thiếu đỉnh thì lấy một cạnh có trọng số nhỏ nhất trong lát cắt của tập các đỉnh đã tới.
>
> Cả hai đều cho một cây khung nhỏ nhất. Nếu mọi trọng số khác nhau thì chỉ có một cây như vậy.

Đọc $w(e)$ là "trọng số của $e$". Trong truyện, trọng số là giá tiền, còn lát cắt là các chiếc cầu bắc qua đường biên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc tham lam | Chiếc bánh sáu đồng | Nhanh, nhưng cần một lý do |
| Cây khung nhỏ nhất | Phong bì dán kín | Cách rẻ nhất để nối tất cả |
| Kruskal | Mua theo bảng giá, tránh các vòng | Dễ làm bằng tay |
| Prim | Tấm lưới lớn dần từ Arn | Lúc nào cũng liền một mảng khi đang làm |
| Đường biên | Vòng đã đi ra thì phải về | Chứng minh cả hai cách đều đúng |
| Lá cờ | Nhóm nhỏ phải đổi cờ | Biết nhanh một sợi có khép vòng không |
| Không phải lối ngắn nhất | Đi bộ từ Cal sang Bor | Khỏi hỏi nhầm tấm lưới |

## Thử nghĩ xem

1. Chiếc cầu từ Eld đến Fyr đóng cửa, sợi cáp ở đó phải gỡ. Chiếc cầu nào thay được với giá rẻ nhất, và vì sao không cần làm lại từ đầu?
2. Nếu có một làng trả thêm tiền cho thợ để được treo một sợi cáp, khiến giá của sợi ấy nhỏ hơn số 0, thì quy tắc của Oliver làm gì? Lý do với đường biên có còn đúng không?
3. Hãy lật ngược quy tắc: bắt đầu với cả mười một sợi, và lúc nào cũng gỡ sợi *đắt nhất* trong những sợi nằm trên một vòng. Bạn thử xem. Còn lại tấm lưới nào, và bạn đoán được điều gì?

::: {.answers}
**Lời giải.**

1. Bor đến Cal, giá 11. Thiếu Eld đến Fyr, tấm lưới rời thành hai mảng, và đường biên chạy quanh Cal, Fyr và Gor. Qua đó chỉ còn Bor đến Cal và Cal đến Eld (12). Năm sợi kia vốn là sợi rẻ nhất qua những đường biên của riêng chúng, bớt đi một chiếc cầu thì chúng vẫn là rẻ nhất. Tổng mới là $33-9+11=35$.
2. Quy tắc lấy sợi ấy trước tiên, và như thế là đúng. Trong lý do trên, ta chỉ so sánh hai giá với nhau. Không chỗ nào ta cần đến việc giá lớn hơn số 0.
3. C-E (12), B-C (11) và A-D (10) bị gỡ. E-F (9) và A-B (8) không còn nằm trên vòng nào, nên được giữ. C-G (7) bị gỡ, C-F (6) và F-G (5) được giữ, B-D (4) bị gỡ. Còn lại đúng tấm lưới của Oliver. Cách này lúc nào cũng cho một tấm lưới rẻ nhất: sợi đắt nhất của một vòng có thể đổi lấy một sợi khác trên vòng.
:::

## Ghi chú lịch sử

**Câu hỏi từ Moravia.** Đầu những năm 1920, Công ty Điện lực Tây Moravia ở thành phố Brno muốn biết cách nối các nơi bằng một mạng dây ngắn nhất. Câu hỏi đến tay nhà toán học trẻ Otakar Borůvka, và ông công bố lời giải năm 1926. Ông cho mọi nhóm cùng lớn lên một lúc, mỗi nhóm theo đường dây ngắn nhất của mình. Tháng Hai năm 1929, Vojtěch Jarník viết thư cho ông, nêu một cách đơn giản hơn: bắt đầu từ một nơi và để một tấm lưới lớn dần. Đó là cách của Alice.

*Nguồn: A. Schrijver, "On the history of combinatorial optimization (till 1960)", trang 27 đến 30, homepages.cwi.nl/~lex/files/histco.pdf, truy cập ngày 31 tháng 12 năm 2026.*

**Hai cái tên từ nước Mỹ.** Joseph Kruskal công bố cách của Oliver năm 1956. Ông biết công trình của Borůvka qua một bản dịch đánh máy mà ông viết là không rõ gốc gác. Năm sau đến lượt Robert Prim ở Bell Laboratories, người đi tìm mạng viễn thông ngắn nhất. Ông chuộng cách của Alice hơn, vì máy tính làm theo cách ấy thì không phải kiểm tra xem có vòng hay không. Jarník đã tìm ra cách này trước ông, nhưng nhiều cuốn sách vẫn gọi nó theo tên Prim.

*Nguồn: A. Schrijver, "On the history of combinatorial optimization (till 1960)", trang 27 đến 30, homepages.cwi.nl/~lex/files/histco.pdf, truy cập ngày 31 tháng 12 năm 2026.*
