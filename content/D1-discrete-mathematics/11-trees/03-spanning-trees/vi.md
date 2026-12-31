---
title: Tấm lưới trong tấm lưới
form: 2
quote: "Tôi được tặng một dải ruy băng, một lan can và một bài diễn văn. Chẳng ai nhắc gì đến cáp."
by: "Chiếc cầu từ Cal đến Gor"
---

Mười một chiếc cầu được khánh thành trong cùng một buổi sáng. Cầu nào cũng có dải ruy băng riêng, nhưng cả vùng chỉ có một cái kéo, nên buổi sáng ấy kéo dài đến tối.

Đây là các chiếc cầu giữa bảy đảo: Arn đến Bor, Arn đến Dun, Bor đến Cal, Bor đến Dun, Bor đến Eld, Cal đến Eld, Cal đến Fyr, Cal đến Gor, Dun đến Eld, Eld đến Fyr và Fyr đến Gor. Từ nay, cáp dẫn điện sẽ treo dưới gầm cầu, băng không với tới. Không sợi nào nằm dưới đáy biển nữa. Nơi nào có cầu thì mới treo được cáp.

Alice vẽ bản đồ, mỗi đảo một chấm, mỗi chiếc cầu một nét nối. (Trong chương 10, chữ *cầu* có nghĩa khác: đó là nét mà bỏ đi thì đồ thị rời ra. Ở đây, cầu chỉ là chiếc cầu để đi qua.) Bánh xe làm ra điện vẫn ở Fyr. Và vẫn như trước, bảy đảo chỉ cần sáu sợi cáp nếu các sợi ấy làm thành một cây, tức một tấm lưới liền một mảng, không có vòng.

![Hình 1. Bảy hòn đảo và mười một chiếc cầu.](figs/01-vi.svg)

Nhưng lần này không ai được tự ý chọn nét nối. Câu hỏi là *bên trong* các chiếc cầu có tấm lưới nào như thế không. Một cây chỉ dùng các nét của một đồ thị cho trước và đi tới mọi chấm của đồ thị ấy gọi là một **cây khung** của đồ thị. Trong truyện này, đó là tấm lưới cáp nằm trong tấm lưới cầu.

## Năm chiếc cầu không có gì

Oliver làm tính trừ. Mười một chiếc cầu, sáu sợi cáp, thế thì năm chiếc cầu không có cáp. Và để công bằng, cậu bốc thăm trong một chiếc mũ. Cậu bốc trúng năm chiếc: Arn đến Dun, Bor đến Cal, Bor đến Dun, Cal đến Gor và Fyr đến Gor.

![Hình 2. Sáu sợi cáp dưới những chiếc cầu còn lại. Gor tối, còn C, E, F làm thành một vòng.](figs/02-vi.svg)

Treo xong sáu sợi cáp, Gor vẫn tối. Cả hai chiếc cầu của Gor đều đã nằm trong mũ. Sáu đảo kia chỉ cần năm sợi là đủ. Thế nên trong sáu sợi ắt có một sợi thừa: Cal, Eld và Fyr làm thành một vòng.

Đủ số cáp thôi thì chưa xong. Có $462$ cách chọn năm chiếc trong mười một chiếc cầu, và trong $318$ cách, có đảo phải chịu tối. (Hai con số này do một cái máy thử hết mọi cách mà ra. Tạm thời bạn hãy tin như vậy. Đến truyện 11.7 ta sẽ có cách tìm ra chúng bằng bút chì.) Không thể phó mặc cho chiếc mũ được. Phải có một quy tắc cho biết chiếc cầu nào không cần cáp.

## Cách thứ nhất: mở các vòng

Bà Dallisk cứ treo cho thừa đã, rồi mới bớt. Bà tưởng tượng mình treo cáp dưới cả mười một chiếc cầu. Đảo nào cũng sáng, nhưng có những cái vòng. Rồi bà tìm một vòng và gỡ *một* sợi cáp của vòng ấy.

Gỡ như thế có được không? Hai đầu của sợi cáp vẫn còn gắn với nhau, nhờ phần còn lại của vòng. Ai trước đây đi qua sợi cáp này thì nay đi đường dài hơn, vòng ra phía sau, và vẫn tới nơi. Mọi đảo vẫn dính với nhau. Điều đó đúng với sợi cáp nằm trên một vòng, và chỉ đúng với những sợi như vậy.

| Bước | Vòng bà nhìn thấy | Sợi cáp phải gỡ | Số cáp còn lại |
|---:|---|---|---:|
| 1 | A, B, D | A đến D | 10 |
| 2 | B, D, E | B đến D | 9 |
| 3 | C, E, F | C đến E | 8 |
| 4 | C, F, G | C đến G | 7 |
| 5 | B, C, F, E | B đến C | 6 |

![Hình 3. Mười một sợi cáp, rồi năm lần bớt đi một sợi. Sợi màu cam là sợi sắp bị gỡ. Cuối cùng không còn vòng nào.](figs/03-vi.svg)

Không có bước thứ sáu. Mỗi bước bớt một sợi, nên thế nào cũng có lúc dừng, và chỉ dừng khi không còn vòng. Cái còn lại khi ấy liền một mảng và không có vòng, vậy nó là một cây. Cây ấy tới đủ bảy đảo, vì dọc đường không đảo nào bị bỏ rơi. Ở mỗi bước bà Dallisk đều được chọn, và nếu chọn khác thì bà đã có một tấm lưới khác. Nhưng lần nào cũng là năm bước, vì cây nào trên bảy đảo cũng có sáu sợi cáp.

::: {.verse}
**Sợi nào bỏ được**

| Đi tìm lấy một cái vòng,
| Rút đi một sợi, vẫn thông như thường.
| Còn vòng thì cứ theo đường
| Rút thêm sợi nữa, phố phường sáng choang.
| Hết vòng, thôi nhé, rõ ràng
| Sợi nào cũng quý như vàng, chớ tham.
:::

## Cách thứ hai: để tấm lưới lớn dần

Cách thứ nhất cần nhìn ra vòng, mà muốn thế phải có bản đồ. Alice tìm một cách không cần bản đồ. Cô xuất phát từ Fyr, kéo theo một xe cáp, và chỉ đặt cho mình một quy tắc: *chiếc cầu nào dẫn sang một đảo chưa có điện thì treo cáp dưới chiếc cầu ấy.*

Theo quy tắc này, mỗi sợi cáp mang về đúng một đảo mới. Sau sáu sợi thì cả bảy đảo đều sáng. Vòng không thể xuất hiện, vì sợi cuối cùng của một vòng phải dẫn tới một đảo đã có điện. Và cô cũng không thể bị kẹt giữa chừng: chừng nào còn đảo tối thì còn một chiếc cầu nối một đảo sáng với một đảo tối, vì các chiếc cầu nối liền tất cả các đảo.

Đi theo thứ tự nào thì quy tắc không nói. Trong chương 10 ta đã gặp hai thứ tự để lần theo một đồ thị. Theo thứ tự thứ nhất, cô ghé mọi láng giềng của Fyr trước, rồi đến láng giềng của họ, cứ thế: đó là tìm kiếm theo chiều rộng. Theo thứ tự thứ hai, cô đi xa mãi đến khi hết chỗ mới, lúc ấy mới quay lại: đó là tìm kiếm theo chiều sâu. Khi có nhiều đảo để chọn, cô lấy đảo đứng trước trong bảng chữ cái.

| Thứ tự | Các sợi cáp, lần lượt |
|---|---|
| Hết láng giềng rồi mới đi xa | F đến C, F đến E, F đến G, C đến B, E đến D, B đến A |
| Đi xa hết mức | F đến C, C đến B, B đến A, A đến D, D đến E, rồi quay lại qua A và B về C, C đến G |

![Hình 4. Hai tấm lưới lớn dần từ F. Trái: hết láng giềng rồi mới đi xa. Phải: đi xa hết mức. Các số cho biết thứ tự.](figs/04-vi.svg)

Cả hai đều là cây khung, và là hai cây khác nhau. Trong tấm lưới bên trái, đảo nào cũng cách bánh xe ít sợi cáp nhất có thể. Trên bản đồ nào cũng vậy: ghé hết láng giềng trước thì đảo gần được tới trước đảo xa. Tấm lưới bên phải không bảo đảm điều đó. Ở đấy, điện đến Eld phải đi vòng qua Cal, Bor, Arn và Dun, dù Eld ở ngay sát Fyr.

Câu hỏi mùa đông đã có lời đáp, mà có đến hai cách trả lời: **đồ thị liên thông thì có cây khung.** Chiều ngược lại rất dễ. Nếu có cây khung thì từ mỗi chấm đi theo cây sẽ tới mọi chấm khác, nên đồ thị liên thông. Giả sử có hòn đảo thứ tám không có chiếc cầu nào thì sẽ không có tấm lưới nào cho cả tám đảo. Khi ấy mỗi mảng của đồ thị có cây riêng, và các cây ấy hợp lại gọi là một **rừng khung**.

## Đổi một lấy một

Tháng Tư, bà Dallisk treo lại tấm lưới cũ: Arn đến Bor, Bor đến Eld, Dun đến Eld, Eld đến Fyr, Cal đến Fyr, Fyr đến Gor. Tháng Năm, cột buồm của một con tàu vướng phải sợi cáp dưới chiếc cầu từ Bor đến Eld và kéo đi mất. Arn và Bor tối om.

Sợi cáp mới có nhất thiết phải treo dưới đúng chiếc cầu ấy không? Thiếu sợi kia, tấm lưới rời thành hai mảng, một bên là Arn và Bor, bên kia là năm đảo còn lại. Sợi nào bắc từ bên này sang bên kia cũng nối lại được hai mảng. Có bốn chiếc cầu bắc sang như vậy: Bor đến Eld, nhưng còn có Arn đến Dun, Bor đến Dun và Bor đến Cal. Bà Dallisk đi ngay trong đêm, và chọn chiếc cầu gần giường bà nhất.

![Hình 5. Sợi cáp từ B đến E đã mất. Mỗi chiếc cầu trong bốn chiếc màu cam đều nối lại được hai mảng.](figs/05-vi.svg)

Cũng có thể làm theo thứ tự ngược lại, khi ấy không ai phải chịu tối dù chỉ một giây. Giả sử tấm lưới đang lành lặn, và chiếc cầu từ Bor đến Eld sắp được sơn lại. *Trước hết* bà Dallisk treo thêm một sợi, chẳng hạn từ Arn đến Dun. Bây giờ có một vòng, và chỉ một. Bởi vì vòng nào cũng phải dùng sợi mới, trước đó làm gì có vòng, mà trên cây thì từ Arn đến Dun chỉ có đúng một lối, qua Bor và Eld. Vòng ấy là Arn, Bor, Eld, Dun. *Sau đó* gỡ sợi nào trên vòng cũng được, và Bor đến Eld là một trong số đó.

![Hình 6. Sợi mới từ A đến D khép một vòng. Gỡ sợi nào trong bốn sợi trên vòng cũng được, còn những sợi khác thì không.](figs/06-vi.svg)

Đó là phép **đổi cạnh**: thêm một sợi, được một vòng, rồi bớt một sợi trên vòng ấy. Kết quả lại là một cây khung.

## Có bao nhiêu tấm lưới?

Một đồ thị có bao nhiêu cây khung, đó là một câu hỏi riêng. Ta coi hai cây khung là khác nhau nếu có một chiếc cầu mang cáp ở cây này mà không mang cáp ở cây kia.

Nếu đồ thị là một cây thì có một cây khung, là chính nó. Nếu đồ thị là một vòng gồm $n$ đảo thì phải thiếu đúng một sợi, và sợi nào trong $n$ sợi cũng được, nên có $n$ cây khung. Bây giờ chỉ lấy bốn đảo Arn, Bor, Dun, Eld và năm chiếc cầu giữa chúng. Một tấm lưới cần ba sợi cáp. Số cách chọn ba trong năm thứ được viết là $\binom{5}{3}$. Chọn chiếc cầu thứ nhất, thứ hai rồi thứ ba thì có $5\cdot4\cdot3=60$ cách, nhưng mỗi bộ ba chiếc cầu bị đếm theo $6$ thứ tự, nên $\binom{5}{3}=\frac{60}{6}=10$. (Số $462$ ở đầu truyện cũng là một số như thế, $\binom{11}{5}$.) Ba sợi trên bốn đảo chỉ hỏng khi khép thành vòng, mà với ba sợi thì đó chỉ có thể là vòng ba đảo. Có hai vòng như vậy: Arn, Bor, Dun và Bor, Dun, Eld. Vậy có $10-2=8$ tấm lưới.

![Hình 7. Cả mười cách chọn ba trong năm chiếc cầu. Hai cách trong đó là vòng, và để một đảo chịu tối.](figs/07-vi.svg)

Trong tường các tòa nhà văn phòng cũng có lưới nằm trong lưới. Ở đó nhiều máy tính nối với nhau qua những chiếc hộp gọi là bộ chuyển mạch. Người ta lắp giữa các hộp nhiều cáp hơn mức cần thiết, phòng khi có sợi hỏng. Nhưng một tin gửi cho tất cả sẽ chạy mãi trong vòng cáp mà không bao giờ dừng. Vì vậy các hộp tự thỏa thuận với nhau một cây khung. Chúng chỉ dùng cáp của cây ấy, các sợi khác chờ. Khi một sợi đứt, một trong các sợi đang chờ sẽ vào thay. Đó chính là việc bà Dallisk sửa cáp ban đêm, chỉ khác là không ai phải thức dậy.

## Con đường đã đi

![Hình 8. Con đường của câu chuyện này.](figs/08-vi.svg)

::: {.verse}
**Đổi một sợi**

| Thêm vào một sợi mà trông:
| Trên cây sinh đúng một vòng, thế thôi.
| Rút trên vòng ấy mà coi:
| Sợi nào cũng được, xong rồi lại cây.
:::

Các ông trưởng đảo kiên nhẫn ngồi nghe hết. Rồi ông trưởng đảo Dun giơ tay hỏi giá bao nhiêu, vì cầu dài thì cáp treo dưới cầu cũng dài. Tấm lưới nào trong số này cũng cho ánh sáng. Tấm nào rẻ nhất?

## Bí mật toán học

> **Cây khung** của đồ thị $G$ là một cây chứa mọi đỉnh của $G$ và có các cạnh đều là cạnh của $G$. Một đồ thị có cây khung khi và chỉ khi nó liên thông.
>
> **Cách một.** Chừng nào một đồ thị liên thông còn chu trình thì bỏ đi một cạnh của một chu trình. Đồ thị vẫn liên thông, và cuối cùng còn lại một cây khung. Với $n$ đỉnh và $m$ cạnh, cần $m-n+1$ bước.
>
> **Cách hai.** Xuất phát từ một đỉnh của một đồ thị liên thông. Chừng nào còn đỉnh chưa tới thì thêm một cạnh nối một đỉnh đã tới với một đỉnh chưa tới. Sau $n-1$ cạnh, ta có một cây khung. Tìm kiếm theo chiều rộng và tìm kiếm theo chiều sâu là hai cách làm việc này.
>
> **Đổi cạnh.** Cho $T$ là một cây khung của $G$ và $e$ là một cạnh của $G$ không nằm trong $T$. Khi đó $T+e$ có đúng một chu trình. Với mỗi cạnh $f$ trên chu trình ấy, $T+e-f$ là một cây khung của $G$.
>
> Số cây khung của $G$ được viết là $\tau(G)$. Cây có $\tau=1$, và chu trình có $n$ đỉnh có $\tau=n$.
>
> Đồ thị không liên thông có **rừng khung**: mỗi thành phần liên thông một cây khung.

Đọc $T+e-f$ là "$T$ thêm cạnh $e$ và bớt cạnh $f$". Dấu $\tau$ là chữ tau của tiếng Hy Lạp, ở đây chỉ số cây khung.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cây khung | Tấm lưới cáp dưới tấm lưới cầu | Nối mọi chấm của một đồ thị cho trước bằng số nét ít nhất |
| Mở vòng | Gỡ năm sợi mà không ai chịu tối | Tìm cây khung khi có bản đồ |
| Để lưới lớn dần | Chiếc xe chở cáp xuất phát từ Fyr | Tìm cây khung khi không có bản đồ |
| Vá chỗ đứt | Cột buồm tháng Năm và bốn chiếc cầu | Nét nào bắc qua hai mảng cũng dùng được |
| Đổi cạnh | Chiếc cầu sắp được sơn lại | Đi từ cây này sang cây khác mà không ai chịu tối |
| Chọn rồi loại các vòng | Mười cách chọn, hai cách hỏng | Đếm cây khung của đồ thị nhỏ |

## Thử nghĩ xem

1. Một đồ thị liên thông có $10$ chấm và $14$ nét. Phải bỏ đi bao nhiêu nét để được một cây khung, và vì sao con số ấy không phụ thuộc vào cách chọn?
2. Hai hình tam giác có chung một chấm và không chung gì khác. Đồ thị này có bao nhiêu cây khung? Hãy tìm một lý do mà không cần vẽ hết.
3. Nếu cây khung *nào* cũng cần đến một chiếc cầu, thì điều đó nói gì về chiếc cầu ấy?

::: {.answers}
**Lời giải.**

1. Cây nào có mười chấm cũng có chín nét. Vậy phải bỏ $14-9=5$ nét, dù chọn nét nào.
2. Trong mỗi tam giác phải thiếu đúng một nét: không thiếu nét nào thì có vòng, thiếu hai nét thì một chấm bị rời ra. Chọn ở tam giác này không ảnh hưởng đến tam giác kia. Do đó có $3\cdot 3=9$ cây khung.
3. Không có chiếc cầu ấy thì không có tấm lưới nào cả, nghĩa là các đảo không còn dính với nhau. Chiếc cầu ấy không nằm trên vòng nào. Một nét như vậy chính là cái mà chương 10 gọi là cầu, hay cạnh cầu.
:::

## Ghi chú lịch sử

**Cái cây trong dây mạng.** Năm 1980, kỹ sư Radia Perlman vào làm ở hãng Digital Equipment Corporation và được giao một bài toán về những mạng để các máy tính chia sẻ thông tin. Bà tìm ra lời giải rất nhanh, đó là giao thức cây khung (Spanning Tree Protocol). Một mạng có thể có nhiều đường nối hơn mức cần thiết. Giao thức tìm trong mạng một cây khung và tắt những đường nối không thuộc cây. Nhờ vậy, giữa hai điểm bất kỳ của mạng chỉ có một lối đang hoạt động, còn các đường nối kia vẫn ở đó để dự phòng.

*Nguồn: Lemelson-MIT Program, "Radia Perlman", lemelson.mit.edu/resources/radia-perlman, truy cập ngày 31 tháng 12 năm 2026.*
