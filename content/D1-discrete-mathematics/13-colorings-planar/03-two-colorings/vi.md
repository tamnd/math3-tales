---
title: Đỏ trắng, hay là chịu
form: 2
quote: "Thị trấn đã bắc cây cầu này trong một đêm. Xin đừng hỏi lý do."
by: "Biển treo ở một cây cầu mới"
---

Lần đầu tiên sau bốn mươi năm, bác thợ sơn đi được thẳng người, vì bác chỉ mang hai thùng, mỗi tay một thùng. Tay trái thùng đỏ, tay phải thùng trắng. Tòa thị chính muốn chín hòn đảo tiếp theo chỉ có hai màu ấy, không thêm màu nào.

Đến quán cà phê trên đảo đầu tiên, bác trải bản đồ ra bàn. Các đảo mang chữ cái: A, C, E, F, G, K, L, M và N. Oliver hỏi B và D đâu mất rồi. Chìm trong trận bão lớn, bác đáp, mà chẳng ai chịu sơn lại hết các biển tên.

Bản đồ có mười cây cầu, trông rất hiền lành. Nhưng sau lần trước, bác thợ sơn đã khôn ra. Màu hôm nay đúng, mai có khi lại vướng. Bác không muốn sơn đến đảo thứ tám rồi mới biết đảo thứ ba sai. Chưa quét nhát chổi nào, có biết trước được đỏ và trắng có đủ hay không?

![Hình 1. Chín hòn đảo và mười cây cầu. Quán cà phê ở đảo A.](figs/01-vi.svg)

## Không còn gì để chọn

Họ bắt đầu từ quán cà phê, và đảo A thành màu đỏ. Lúc ấy Alice mới nhận ra rằng đó là lần chọn cuối cùng trong ngày. C và E có cầu sang A, nên phải trắng. F và G có cầu sang E, còn N có cầu sang C, nên cả ba phải đỏ. K nối với F và L nối với G, nên cả hai phải trắng, và M ở sau K phải đỏ. Có năm thùng thì lúc nào cũng còn chọn được. Chỉ có hai thùng thì đảo nào sơn xong cũng ra lệnh cho hàng xóm.

Bên cạnh mỗi đảo, cô ghi xem từ quán cà phê đến đó phải qua ít nhất mấy cây cầu. Con số này gọi là **khoảng cách** từ A. Nó đếm số cầu, còn cầu dài hay ngắn thì không kể.

| Khoảng cách đến quán | Đảo | Màu |
|---|---|---|
| $0$ | A | đỏ |
| $1$ | C, E | trắng |
| $2$ | F, G, N | đỏ |
| $3$ | K, L | trắng |
| $4$ | M | đỏ |

Vậy quy tắc rất ngắn: khoảng cách chẵn thì đỏ, khoảng cách lẻ thì trắng. Đồ thị nào chỉ cần hai thùng mà vẫn giữ đúng quy tắc thì ta nói nó **tô được bằng hai màu**. Ai bắt đầu bằng quán cà phê màu trắng thì được đúng bức hình này với hai màu đổi chỗ cho nhau, và không có bức thứ ba.

![Hình 2. Vẫn bản đồ ấy, có ghi khoảng cách từ quán cà phê. Số chẵn màu đỏ, số lẻ màu trắng. Không cây cầu nào có hai đầu cùng màu.](figs/02-vi.svg)

Nhưng không phải cây cầu nào cũng đã góp phần quyết định. L trắng là vì G, còn cây cầu từ L sang N thì chưa ai hỏi đến. Biết đâu nó nối hai đảo cùng trắng. Alice xem lại cây cầu ấy rồi xem tất cả các cây khác, và mọi thứ đều ổn: L trắng, N đỏ. Có phải chỉ là chuyện may rủi không?

## Đi một vòng rồi về

Chỗ nguy hiểm là chỗ ta gặp lại một đảo đã sơn, và điều đó xảy ra trên một vòng. Một **vòng** là một lối đi qua ít nhất ba đảo, không ghé đảo nào hai lần, rồi có cầu để về lại đảo đầu tiên. Vì vậy bác thợ sơn thử nghĩ về một vòng đứng riêng. Đi dọc vòng, bác sơn đỏ, trắng, đỏ, trắng. Mọi việc êm đẹp cho đến đảo cuối cùng. Đảo này là hàng xóm của đảo ngay trước nó, và cũng là hàng xóm của đảo đầu tiên, mà đảo đầu tiên màu đỏ.

| Số đảo trong vòng | Đi dọc vòng | Đảo cuối đứng giữa | Số màu ít nhất |
|---|---|---|---|
| $3$ | đỏ, trắng, ? | trắng và đỏ | $3$ |
| $4$ | đỏ, trắng, đỏ, ? | đỏ và đỏ | $2$ |
| $5$ | đỏ, trắng, đỏ, trắng, ? | trắng và đỏ | $3$ |
| $6$ | đỏ, trắng, đỏ, trắng, đỏ, ? | đỏ và đỏ | $2$ |

Nếu số đảo chẵn thì đảo áp chót màu đỏ, và màu trắng khép vòng lại. Nếu số đảo lẻ thì đảo áp chót màu trắng, và đảo cuối không thể nhận màu nào trong hai màu. Bước nào cũng bị bắt buộc như lúc nãy, nên không có cách sơn nào khác cứu được. Chỉ cần thêm màu thứ ba cho đảo cuối là xong.

![Hình 3. Vòng sáu đảo khép lại được. Ở vòng năm đảo, đảo cuối có một hàng xóm trắng và một hàng xóm đỏ.](figs/03-vi.svg)

Vòng lẻ cần ba màu, và vòng to không dễ hơn vòng nhỏ. Vòng 101 đảo cũng hỏng y như một tam giác. Nếu trong một bản đồ có một vòng như thế, nằm ở đâu cũng vậy, thì hai màu không đủ cho cả bản đồ, vì chỉ riêng cái vòng ấy, hai màu đã không xuể. Trên chín đảo của ta có những vòng như A, C, F, E gồm bốn đảo, và A, C, N, L, G, E gồm sáu đảo. Vòng nào cũng chẵn.

::: {.verse}
**Đảo cuối cùng của vòng**

| Đỏ, trắng, rồi đỏ, trắng,
| Vòng sáu khép lại ngay.
| Đỏ, trắng, rồi đỏ, trắng,
| Vòng năm kẹt chỗ này:
|
| Đảo cuối nhìn bên trái,
| Tường trắng như bình vôi.
| Quay sang nhìn bên phải,
| Tường đã đỏ mất rồi.
:::

## Cây cầu trong một đêm

Sáng hôm sau mọi đảo đã sơn xong, và có thêm một cây cầu mới. Thị trấn bắc nó trong đêm, từ K sang L, vì ông thợ làm bánh ở K và mẹ ông ở L vừa làm lành với nhau. K màu trắng, L cũng màu trắng.

"Thì ta sơn L thành đỏ," bác thợ sơn nói.

Nhưng L có hàng xóm G màu đỏ. Vậy G phải thành trắng, rồi E phải thành đỏ, A trắng, C đỏ, F trắng, và K đỏ. Bác đã đi hết một lượt bản đồ, để rồi K đỏ, L cũng đỏ, và cây cầu giữa hai đảo vẫn có hai đầu cùng màu như trước.

"Không có cách nào tô bằng hai màu đâu ạ," Alice nói, "và cháu chỉ cần một ngón tay để cho bác thấy vì sao."

K và L cách quán cà phê bằng nhau, đều là ba cây cầu. Từ mỗi đảo, cô lần theo một đường ngắn nhất trở về quán, từng cây cầu một. Từ K cô về qua F, rồi E, rồi A. Từ L cô về qua G, rồi E, rồi A. Đi đường ngắn nhất khác, qua C hay qua N, thì cũng được. Hai đường gặp nhau lần đầu ở E. Hai cây cầu từ K đến E, hai cây cầu từ L đến E, thêm cây cầu mới từ K sang L là thành một vòng. Vòng ấy có $2+2+1=5$ cây cầu, và cũng bấy nhiêu đảo. Đó là một vòng lẻ, E, F, K, L, G, mà với vòng lẻ thì hết hy vọng.

![Hình 4. Hai đường về ngắn nhất từ K và từ L gặp nhau ở E. Cùng với cây cầu mới, chúng khép thành một vòng năm.](figs/04-vi.svg)

Trên bản đồ này không có ba đảo nào đôi một nối với nhau, nên phép thử nhanh ở 13.1 chỉ nói được "ít nhất là hai". Chính năm đảo của cái vòng làm cho bản đồ quá khó với hai màu.

## Vì sao luôn kết thúc theo một trong hai cách

Chuyện ở K và L xảy ra trên mọi bản đồ liền một mảnh, nghĩa là đi theo các cây cầu thì từ đảo nào cũng đến được đảo nào. Hãy sơn theo khoảng cách từ một đảo nào đó, chẵn thì đỏ, lẻ thì trắng, rồi xem lại tất cả các cây cầu. Nếu không cây nào có hai đầu cùng màu thì cách sơn ấy đúng. Bây giờ giả sử có một cây cầu mà hai đầu cùng màu.

Gọi hai đầu của nó là $u$ và $v$. Ai đã biết đường từ đảo xuất phát đến $u$ thì chỉ cần qua thêm một cây cầu này là đến $v$. Vậy $v$ xa hơn $u$ nhiều nhất một bước, và cũng như thế, $u$ xa hơn $v$ nhiều nhất một bước. Hai khoảng cách hơn kém nhau nhiều nhất $1$. Nhưng hai số chẵn không bao giờ hơn kém nhau đúng $1$, hai số lẻ cũng không. Vậy hai khoảng cách bằng nhau. Từ hai đầu cầu, hãy đi về theo đường ngắn nhất, mỗi lần một cây cầu, cho đến chỗ hai đường gặp nhau lần đầu. Có nhiều đường ngắn nhất thì chọn đường nào cũng được. Lúc xuất phát hai đầu xa như nhau, và qua mỗi cây cầu thì gần thêm đúng một. Vậy tính đến đảo gặp nhau, hai đường có số cầu bằng nhau. Gọi số ấy là $k$. Cùng với cây cầu phạm quy tắc, ta có một vòng gồm

$$k+k+1=2k+1$$

cây cầu, và đó là số lẻ, dù $k$ bằng bao nhiêu. Vậy cách làm này luôn kết thúc bằng một cách sơn, hoặc bằng một vòng lẻ.

**Một đồ thị tô được bằng hai màu khi và chỉ khi nó không có vòng lẻ.** Nếu bản đồ gồm nhiều mảnh rời thì làm như thế trong từng mảnh.

![Hình 5. Hai kết cục của cách làm. Hoặc mọi cây cầu đều ổn, hoặc cây cầu phạm quy tắc đầu tiên khép thành một vòng lẻ.](figs/05-vi.svg)

Câu trả lời nào thì người vắng mặt cũng tự kiểm tra lại được. Với một cách sơn, chỉ cần xem từng cây cầu. Với câu "không được", chỉ cần đi một lượt quanh vòng lẻ và đếm. Từ ba màu trở lên thì chưa ai biết cách kiểm tra nhanh nào cho câu "không được" mà đúng với mọi bản đồ. Với các môn thi ở 13.1, Alice đã phải tự tìm một lý do riêng.

Bản đồ không có vòng nào thì gọi là cây, như ở chương 11. Cây không có vòng lẻ, nên đỏ và trắng luôn đủ, nhiều nhánh đến đâu cũng thế. Còn bàn cờ vua là một cách tô bằng hai màu mà bạn đã quen. Quân mã đi thẳng hai ô rồi rẽ ngang một ô. Thế là ba bước, mỗi bước đổi màu ô một lần, nên nhảy xong bao giờ nó cũng sang ô khác màu. Quân mã có thể về lại ô đầu tiên sau 4 hoặc 6 nước nhảy, nhưng sau 5 nước thì không bao giờ.

## Con đường đã đi

![Hình 6. Từ những màu bị bắt buộc đến vòng lẻ.](figs/06-vi.svg)

Alice viết cho tòa thị chính năm chữ cái E, F, K, L, G và nhờ người ta đi thử một vòng. Ngay tối hôm ấy có thư trả lời: được dùng thùng thứ ba cho đảo L. Thùng xanh được mở, và từ đó cả mười một cây cầu đều ổn.

Bác thợ sơn thì đang nghĩ đến tiền. Theo quy tắc ở 13.2, việc nào bác cũng mang theo số thùng nhiều hơn một so với số cầu lớn nhất ở một đảo, và thường thì thùng cuối cùng lại về nhà còn nguyên nắp. Thùng chưa mở thì cửa hàng sơn nhận lại. Vậy có thể để luôn thùng cuối ấy ở cửa hàng ngay từ đầu không?

## Bí mật toán học

> **Tô bằng hai màu:** một cách tô màu chỉ dùng hai màu. Đồ thị có cách tô như thế gọi là **đồ thị hai phía**: có thể chia các đỉnh thành hai nhóm sao cho cạnh nào cũng đi từ nhóm này sang nhóm kia.
>
> **Các vòng:** vòng có $n\ge3$ đỉnh, tức là một chu trình, viết là $C_n$. Nếu $n$ chẵn thì $\chi(C_n)=2$. Nếu $n$ lẻ thì $\chi(C_n)=3$.
>
> **Định lý:** một đồ thị tô được bằng hai màu khi và chỉ khi nó không có chu trình nào có số đỉnh lẻ.
>
> **Cách làm:** trong mỗi thành phần liên thông (mỗi mảnh) chọn một đỉnh $r$, và gọi $d(v)$ là khoảng cách từ $r$ đến $v$, tức là số cạnh ít nhất trên một đường đi. Tô $v$ màu đỏ nếu $d(v)$ chẵn, màu trắng nếu $d(v)$ lẻ. Nếu cạnh nào cũng có hai đầu khác màu thì đó là một cách tô bằng hai màu. Nếu có một cạnh hai đầu cùng màu thì hai đường ngắn nhất từ hai đầu về $r$, tính đến đỉnh đầu tiên mà chúng gặp nhau, cùng với cạnh ấy khép thành một chu trình lẻ.

Trong một mảnh, chỉ có màu đầu tiên là được chọn, nên có đúng hai cách tô bằng hai màu, hoặc không có cách nào. Cách làm này nhanh. Nó chỉ xem mỗi đỉnh và mỗi cạnh vài lần. Với nhiều màu hơn thì chưa ai biết cách làm nào nhanh như thế, như ta đã nghe ở 13.2.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Màu bị bắt buộc | Đảo sơn xong ra lệnh cho hàng xóm | Biết rằng không còn cách thử nào khác |
| Khoảng cách chẵn hay lẻ | Đếm số cầu từ quán cà phê | Sơn cả bản đồ một lượt |
| Vòng lẻ | Đảo cuối đứng giữa trắng và đỏ | Chứng minh hai màu không đủ |
| Cách sơn hoặc vòng lẻ | Hai câu trả lời, câu nào cũng kiểm tra được | Không bao giờ phải nói "tôi không biết" |
| Đồ thị hai phía | Một nhóm đỏ và một nhóm trắng | Thấy cạnh nào cũng đi từ nhóm này sang nhóm kia |
| Cây | Bản đồ không có vòng | Hai màu là đủ |

## Thử nghĩ xem

1. Trên bản đồ cũ có mười cây cầu, thị trấn định bắc thêm một cây từ A sang K. Đỏ và trắng có còn đủ không? Hãy trả lời mà không sơn lại gì cả.
2. "Chỉ tại ta không may. Đáng lẽ phải bắt đầu từ M, và bằng màu trắng." Vì sao sau khi có cây cầu mới từ K sang L, làm thế cũng vô ích?
3. Hình lập phương có tám đỉnh và mười hai cạnh. Hãy coi đỉnh là đảo, cạnh là cầu. Hai màu có đủ không?

::: {.answers}
**Lời giải.** 1. Có. A có khoảng cách 0 nên đỏ, K có khoảng cách 3 nên trắng. Cầu mới có hai đầu khác màu, còn các cầu cũ không thay đổi. 2. Sau màu đầu tiên thì mọi màu đều bị bắt buộc, ai bắt đầu và bằng màu nào cũng vậy. Vòng lẻ E, F, K, L, G đã nằm trên bản đồ từ trước khi có người mở thùng sơn. 3. Đủ. Bắt đầu từ một đỉnh và đếm số cạnh phải đi đến các đỉnh khác: một đỉnh có khoảng cách 0, ba đỉnh có khoảng cách 1, ba đỉnh có khoảng cách 2, và đỉnh đối diện có khoảng cách 3. Khoảng cách cho biết một đỉnh khác đỉnh đầu tiên ở mấy chiều trong ba chiều dài, rộng, cao. Đi qua một cạnh là đổi đúng một chiều, nên khoảng cách tăng hoặc giảm đúng một, và chẵn thành lẻ, lẻ thành chẵn.
:::

## Ghi chú lịch sử

**Câu nói về những vòng chẵn.** Trong một bài báo năm 1916, Dénes Kőnig ở Budapest viết rằng một đồ thị là đồ thị hai phía khi và chỉ khi mỗi chu trình của nó có số cạnh chẵn. Đó chính là quy tắc của truyện này, chỉ là nói cách khác. Kőnig là con trai của một nhà toán học nổi tiếng. Năm 1902 và năm 1905, khi chưa có bằng tiến sĩ, ông đã in hai cuốn sách về các trò chơi toán học, và năm 1936 ông in cuốn giáo trình đầu tiên về đồ thị. Paul Erdős, lúc ấy là sinh viên năm thứ nhất, học môn lý thuyết đồ thị của Kőnig cùng hai người bạn, và chẳng bao lâu cả ba đều bắt đầu tự nêu phỏng đoán rồi chứng minh. Kőnig mất ở Budapest tháng 10 năm 1944, khi người Do Thái trong thành phố đang bị truy bức.

*Nguồn: B. Toft và R. Wilson, "A brief history of edge-colorings", Discrete Mathematics Letters 6, 2021; J. J. O'Connor và E. F. Robertson, "Dénes Kőnig", MacTutor.*
