---
title: Ba con đường tới chuyến tàu đêm
form: 2
quote: "Tôi chưa trễ giờ bao giờ. Tôi chạy lúc nào là đúng lúc ấy, chỉ có hành khách đến sai giờ thôi."
by: "Chuyến tàu đêm, trên tấm áp phích ở nhà ga"
---

Bảng giờ tàu của ga này chưa sai một lần nào. Cả bảng chỉ có một dòng, lồng trong khung mạ vàng: *Tối nay tàu chạy từ sân ga số 1, hoặc là không.*

Cô bé Alice và cậu Oliver kính cẩn đọc một lượt. Rồi hai bạn đọc thêm lượt nữa, vì đọc xong vẫn chưa biết phải xách hành lý đi đâu.

Gọi $p$ là *tối nay tàu chạy từ sân ga số 1*. Bảng giờ tàu nói $p\lor\lnot p$. Bên cạnh, có ai đó bực mình lấy bút chì viết thêm $p\land\lnot p$. Một bảng nhỏ cho thấy hai câu ấy đáng giá bao nhiêu.

| $p$ | $\lnot p$ | $p\lor\lnot p$ | $p\land\lnot p$ |
|:---:|:---:|:---:|:---:|
| Đ | S | Đ | S |
| S | Đ | Đ | S |

Hãy nhìn dọc hai cột cuối. Cột thứ ba toàn Đ. Một công thức đúng ở mọi hàng của bảng chân trị gọi là **hằng đúng**. Cột thứ tư toàn S, và một công thức như thế gọi là **hằng sai**, hay là một **mâu thuẫn**. Câu hằng đúng thì chẳng bao giờ sai, dù có chuyện gì xảy ra, và cũng chính vì thế mà không cho ta biết chuyện gì đang xảy ra. Đêm tàu chạy từ sân ga số 1, câu ấy đúng. Đêm tàu không chạy từ đó, câu ấy cũng đúng. Vậy nghe câu ấy xong, ta không phân biệt được đêm nào với đêm nào.

![Hình 1. Hai tấm bảng có đèn p và đèn "không p". Lúc nào cũng có một trong hai đèn sáng, nên chuông "hoặc" luôn reo, còn chuông "và" không bao giờ reo.](figs/01-vi.svg)

::: {.verse}
**Bảng giờ tàu**

| Tàu chạy từ sân một,
| Hoặc không từ sân này.
| Nắng mưa tôi vẫn đúng,
| Mà bạn biết gì đây?
|
| Vừa có, lại vừa không:
| Ngày nào mà như thế?
| Câu ấy luôn luôn sai,
| Nghe xong, ai cũng kệ.
:::

Nhưng trong việc của logic, câu hằng đúng không hề vô dụng. Buổi chiều, tấm biển cũ và tấm biển mới khớp nhau ở cả bốn hàng. Vậy câu *biển cũ khi và chỉ khi biển mới* đúng ở mọi hàng, tức là một câu hằng đúng. Hai công thức tương đương với nhau khi và chỉ khi câu có dấu "$\Leftrightarrow$" nối giữa hai công thức ấy là hằng đúng.

## Ba tấm biển và hai chỗ nhầm

Ngoài kia có những tấm biển khá hơn. Cô Vernaxa đang lau biển. "Hôm nay biển nào cũng nói đúng, đó là việc của tôi," cô nói. "Tàu chạy từ một trong ba sân ga, và chỉ một thôi. Sân ga nào thì hai bạn phải tự tìm ra, đó là việc của hai bạn."

Ở sân ga số 1 treo tấm biển: *Nếu tàu chạy từ sân ga số 1 thì có khói bay trên nhà ga.* Mà trên nhà ga đúng là có khói, khói xám và dày. Oliver xách túi ra sân ga số 1.

Ở sân ga số 3 treo tấm biển: *Nếu gió thổi từ phía bắc thì tàu không chạy từ sân ga số 3.* Lá cờ trên mái cho biết gió đang thổi từ phía nam. Alice xách túi ra sân ga số 3.

Hai người vẫy nhau qua mấy đường ray. Rồi họ thôi không vẫy nữa, vì một chuyến tàu đâu thể chạy từ hai sân ga. Ít nhất một người đã nhầm, dù cả hai đều bắt đầu từ biển đúng và mắt ai cũng nhìn rõ.

![Hình 2. Ba sân ga với ba tấm biển. Oliver đứng ở sân ga số 1, Alice đứng ở sân ga số 3.](figs/02-vi.svg)

Muốn phá một chuỗi lý lẽ thì làm thế nào? Bảo rằng nghe kết luận thấy không ổn thì chưa đủ. Phải tìm ra một đêm mà mọi tấm biển đều đúng, còn kết luận lại sai.

Alice tìm được ngay một đêm như thế cho chuỗi của Oliver. Giả sử tàu chạy từ sân ga số 2, còn khói thì từ nhà bếp bay lên. Đêm ấy tấm biển ở sân ga số 1 vẫn đúng, vì biển không hứa gì về những chuyến tàu khác. Khói thì có. Vậy mà tàu không ở sân ga số 1. Hai người ngoảnh lại, và qua cửa sổ nhà bếp họ trông thấy giáo sư Abel. Ông nấu súp, rồi bỏ mặc nồi súp ở lại với bếp lửa.

Oliver đáp lại bằng một đêm cho chuỗi của Alice. Gió thổi từ phía nam, tàu chạy từ sân ga số 2. Tấm biển ở sân ga số 3 vẫn đúng, vì biển chỉ nói về gió bắc. Gió thì không thổi từ phía bắc. Vậy mà tàu không ở sân ga số 3.

## Khi nào một chuỗi lý lẽ đứng vững

Giờ thì hai bạn biết mình cần gì. Những tấm biển và những điều mắt thấy là các **tiền đề** của lập luận, còn câu cuối cùng là **kết luận**. Lập luận gọi là **hợp lệ** khi kết luận đúng ở mọi hàng mà tất cả các tiền đề đều đúng. Chỉ một hàng xấu là đủ phá lập luận. Còn nếu không có hàng xấu nào thì lập luận đứng vững mãi, dù các chữ cái nói về chuyện gì. Nói bằng cái tên trong khung mạ vàng thì câu *nếu có tất cả các tiền đề thì có kết luận* là hằng đúng.

Hai chỗ nhầm cùng một kiểu. Cả hai người đã dùng câu "nếu, thì" theo cách không dùng được. Có bốn cách bắt đầu, và một câu về các số cho thấy đủ cả bốn: *nếu một số chia hết cho 6 thì số đó chẵn.*

| Điều đã biết | Điều muốn kết luận | Hợp lệ không? | Vì sao |
|---|---|---|---|
| Số đó chia hết cho 6 ($p$) | Số đó chẵn ($q$) | có | $p$ đúng mà $q$ sai thì câu "nếu, thì" vỡ |
| Số đó không chẵn ($\lnot q$) | Số đó không chia hết cho 6 ($\lnot p$) | có | cũng trường hợp ấy làm câu "nếu, thì" vỡ |
| Số đó chẵn ($q$) | Số đó chia hết cho 6 ($p$) | không | xem số 4 |
| Số đó không chia hết cho 6 ($\lnot p$) | Số đó không chẵn ($\lnot q$) | không | xem số 4 |

Hai hàng đầu dùng được cho mọi câu "nếu, thì" trên đời, vì chỉ có một trường hợp làm câu ấy vỡ, đó là $p$ đúng mà $q$ sai. Người ta vẫn dùng hai cái tên Latinh cũ. Đi từ $p$ đến $q$ là **modus ponens**, cách đặt vào. Đi từ $\lnot q$ đến $\lnot p$ là **modus tollens**, cách bỏ ra. Hàng thứ ba là Oliver với đám khói, cậu đã đọc tấm biển thành mệnh đề đảo. Hàng thứ tư là Alice với ngọn gió, cô đã đọc tấm biển thành mệnh đề phản. Hai lỗi ấy cũng có tên: *khẳng định kết luận* và *phủ định giả thiết*.

![Hình 3. Một câu "nếu, thì" và bốn cách bắt đầu. Hai cách đi được tới đầu bên kia, hai cách thì không.](figs/03-vi.svg)

## Chuỗi thứ ba

Sân ga số 2 treo tấm biển dài hơn: *Tàu chạy từ sân ga số 2, hoặc ghi kẹt.* Và hai bạn vẫn nhớ tấm biển buổi chiều: *Nếu ghi kẹt thì đèn đỏ sáng.* Đứng trên sân ga nhìn ra thì thấy ngọn đèn, và đèn đang tắt.

Gọi $t$ là *tàu chạy từ sân ga số 2*, $p$ là *ghi kẹt*, $q$ là *đèn đỏ sáng*. Các tiền đề là $t\lor p$, $p\Rightarrow q$ và $\lnot q$. Ba chữ cái cho tám hàng, và không trường hợp nào trốn được sang hàng thứ chín.

| $t$ | $p$ | $q$ | $t\lor p$ | $p\Rightarrow q$ | $\lnot q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| Đ | Đ | Đ | Đ | Đ | S |
| Đ | Đ | S | Đ | S | Đ |
| Đ | S | Đ | Đ | Đ | S |
| **Đ** | **S** | **S** | **Đ** | **Đ** | **Đ** |
| S | Đ | Đ | Đ | Đ | S |
| S | Đ | S | Đ | S | Đ |
| S | S | Đ | S | Đ | S |
| S | S | S | S | Đ | Đ |

Chỉ hàng thứ tư có Đ ở cả ba tiền đề, và ở hàng này $t$ đúng. Vậy lập luận hợp lệ: tàu chạy từ sân ga số 2.

Cũng có thể đi tới đó bằng hai bước. Đèn tắt, vậy ghi không kẹt. Đó là modus tollens. Trong hai phần của tấm biển ở sân ga số 2 phải có một phần đúng, mà phần "ghi kẹt" thì sai. Vậy phần kia đúng.

![Hình 4. Chuỗi thứ ba đi trong hai bước. Ba điều cho sẵn ở trên, mỗi ô phía dưới dựa vào các ô phía trên.](figs/04-vi.svg)

Những chứng minh dài đều làm theo lối ấy, và chẳng ai lập bảng cho chúng. Các mắt xích nối được với nhau nhờ **quy tắc bắc cầu**: từ $p\Rightarrow q$ và $q\Rightarrow r$ suy ra $p\Rightarrow r$. Muốn thấy vì sao, ta đi tìm một hàng xấu. Ở hàng ấy $p\Rightarrow r$ phải sai, tức là $p$ đúng và $r$ sai. Còn $q$ thì sao? Nếu $q$ đúng thì $q\Rightarrow r$ vỡ. Nếu $q$ sai thì $p\Rightarrow q$ vỡ. Vậy không có hàng xấu nào, mà ta còn chưa phải viết tám hàng ra giấy.

## Alice quay lại chỗ ngọn đèn

Oliver đã xách cả hai túi lên đến bậc thang thì Alice bảo khoan. Một chuỗi lý lẽ có thể chắc từng mắt xích mà vẫn dẫn tới chỗ sai. Chẳng hạn: *Nếu 7 là số chẵn thì 49 là số chẵn. 7 là số chẵn. Vậy 49 là số chẵn.* Đây là modus ponens, bước nào cũng hợp lệ. Nhưng 49 là số lẻ. Lỗi không ở chuỗi lý lẽ mà ở tiền đề thứ hai.

![Hình 5. Hai câu hỏi cho mỗi lập luận. Cả hai lần đều được trả lời "có" thì mới tin được kết luận.](figs/05-vi.svg)

Vậy lúc nào cũng có hai câu hỏi. *Kết luận có được suy ra không?* Câu này thì bảng chân trị trả lời được. *Các tiền đề có đúng không?* Câu này thì phải có người đi xem. Mà biên bản của thanh tra đã ghi rằng đèn và chuông không phải cả hai đều tốt. Nếu thứ hỏng là đèn thì ghi kẹt cứng đèn cũng cứ tắt.

Alice men theo đường ray tới chỗ ngọn đèn và ấn nút thử. Đèn sáng đỏ. Cô buông tay, đèn tắt. Vậy đèn tốt. Và vì không phải cả hai đều tốt, cô biết luôn cả chuyện của quả chuông, chẳng cần lại gần.

::: {.verse}
**Đêm phá được lý lẽ**

| Muốn hay lý lẽ bền không,
|     Thử tìm lấy một đêm trong muôn ngàn:
| Biển nào cũng đúng hoàn toàn,
|     Mà câu kết luận lại loan tin nhầm.
| Thấy đêm ấy, chớ âm thầm:
|     Chuỗi kia đã đứt, phải cầm bút thay.
| Chứng minh chẳng có đêm này,
|     Thì bao lý lẽ từ nay vững bền.
:::

## Con đường đã đi

![Hình 6. Điều gì dựa trên điều gì. Việc tìm hàng xấu quyết định cho mọi lập luận, còn kết luận đúng thì cần cả lập luận hợp lệ lẫn tiền đề đúng.](figs/06-vi.svg)

Dưới chân cầu thang lên sân ga số 2 có một cánh cổng. Trên cổng ghi: *Chỉ dành cho hành khách nói được vì sao.* Vì sao thì hai bạn nói được. Nhưng cạnh cổng có một ô cửa nhỏ có song sắt, và người thư ký ngồi sau song sắt chẳng biết gì về tàu, về gió hay về súp. Phải viết lý do kỹ đến mức nào thì một người không biết gì cả cũng kiểm tra được?

## Bí mật toán học

> **Định nghĩa.** Một công thức là **hằng đúng** nếu có giá trị Đ ở mọi hàng của bảng chân trị, và là **hằng sai** (một **mâu thuẫn**) nếu có giá trị S ở mọi hàng. Chẳng hạn $p\lor\lnot p$ là hằng đúng, $p\land\lnot p$ là hằng sai.
>
> **Lại nói về tương đương.** $A\equiv B$ khi và chỉ khi $A\Leftrightarrow B$ là hằng đúng.
>
> **Định nghĩa.** Lập luận có các tiền đề $A_1,\dots,A_n$ và kết luận $B$ là **hợp lệ** nếu $B$ đúng ở mọi hàng mà tất cả các tiền đề đều đúng. Nói cách khác, $(A_1\land\dots\land A_n)\Rightarrow B$ là hằng đúng.
>
> **Ba dạng hợp lệ.** *Modus ponens*: từ $p\Rightarrow q$ và $p$ suy ra $q$. *Modus tollens*: từ $p\Rightarrow q$ và $\lnot q$ suy ra $\lnot p$. *Quy tắc bắc cầu*: từ $p\Rightarrow q$ và $q\Rightarrow r$ suy ra $p\Rightarrow r$.
>
> **Hai dạng không hợp lệ.** Từ $p\Rightarrow q$ và $q$ mà kết luận $p$, và từ $p\Rightarrow q$ và $\lnot p$ mà kết luận $\lnot q$. Hàng có $p$ sai và $q$ đúng phá cả hai.

Các số nhỏ trong $A_1,\dots,A_n$ chỉ để đếm tiền đề: cái thứ nhất, cứ thế cho tới cái cuối cùng. Dòng thứ hai đúng vì $\Leftrightarrow$ cho Đ ở những hàng mà hai vế khớp nhau. Hai vế khớp nhau ở mọi hàng thì cả cột toàn Đ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hằng đúng | Bảng giờ tàu trong khung mạ vàng | Luôn đúng, và không báo tin gì mới |
| Hằng sai, mâu thuẫn | Dòng bút chì bực bội bên cạnh | Câu mà không đêm nào làm cho đúng được |
| Lập luận hợp lệ | Không đêm nào mà biển đúng cả, kết luận lại sai | Tin được chuỗi lý lẽ dù chưa biết các chữ cái nói gì |
| Modus ponens, modus tollens | Dùng câu "nếu, thì" từ đầu câu, hoặc từ cuối câu đã bị phủ định | Hai bước làm nên phần lớn các chứng minh |
| Hai dạng sai | Khói từ nồi súp, gió từ phía nam | Tìm ra mắt xích yếu trong một chứng minh hỏng |
| Hợp lệ và đúng | Ngón tay Alice trên nút thử đèn | Nhớ xem cả tiền đề, đừng chỉ xem chuỗi lý lẽ |

## Thử nghĩ xem

1. Công thức $(p\Rightarrow q)\lor(q\Rightarrow p)$ là hằng đúng, hằng sai, hay không phải loại nào trong hai loại ấy?
2. "Có trà hoặc có bánh. Không có trà. Vậy có bánh." Và: "Có trà hoặc có bánh. Có trà. Vậy không có bánh." Lập luận nào hợp lệ? Tìm một hàng xấu cho lập luận còn lại.
3. "Nếu tàu đêm kín chỗ thì cô Vernaxa vui. Cô Vernaxa đang vui. Vậy tàu kín chỗ." Lỗi này tên là gì? Thay câu thứ hai bằng hai câu nào thì được lập luận hợp lệ, và kết luận khi ấy là gì?

::: {.answers}
**Lời giải.** 1. Hằng đúng. Phần đầu chỉ sai khi $p$ đúng và $q$ sai, mà khi ấy $q\Rightarrow p$ đúng. 2. Lập luận đầu hợp lệ: "có trà" sai thì câu "hoặc" cần đến "có bánh". Lập luận sau không hợp lệ. Ở hàng có cả trà lẫn bánh, hai tiền đề đều đúng mà kết luận sai. 3. Đó là lỗi khẳng định kết luận. Với câu "Tàu kín chỗ", ta kết luận được rằng cô Vernaxa vui, theo modus ponens. Với câu "Cô Vernaxa không vui", ta kết luận được rằng tàu không kín chỗ, theo modus tollens.
:::

## Ghi chú lịch sử

**Con chó ở chỗ ba con đường gặp nhau.** Triết gia Hy Lạp Chrysippus kể chuyện một con chó lần theo mùi và đến chỗ ba con đường gặp nhau. Con chó ngửi con đường thứ nhất, ngửi con đường thứ hai, không thấy gì, thế là chạy thẳng vào con đường thứ ba mà chẳng buồn ngửi. Sextus Empiricus nhắc lại chuyện ấy khi viết về việc loài vật cũng biết suy luận. Viết bằng chữ cái, con chó đã nghĩ thế này: A hoặc B hoặc C, không phải A, không phải B, vậy C. Ở sân ga số 2, Oliver và Alice đã dùng đúng dạng ấy với hai phần, khi phần "ghi kẹt" bị loại.

*Nguồn: Mary Mills Patrick, Sextus Empiricus and Greek Scepticism, Project Gutenberg.*
