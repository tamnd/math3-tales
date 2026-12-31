---
title: Xưởng thợ trong toa hành lý
form: 2
quote: "Toa này không để mất món nào cả. Chỉ là chưa ai biết món nào đang nằm ở đâu."
by: "Tờ giấy dán trên cửa toa hành lý"
---

Tàu đêm đang chạy, và chẳng ai muốn ngủ. Ở cuối tàu có toa hành lý. Giữa mấy cái rương và mấy lồng chim kê một chiếc bàn thợ, trên bàn có giấy, bút chì, đồng xu và một chồng vé cũ. Cô Vernaxa cho mọi người dùng thoải mái, vì đêm trên tàu thì dài mà bảng chân trị thì ngắn.

## Phòng thí nghiệm

### 1. Bốn tấm vé từ ga kế tiếp

Ở ga kế tiếp có một tấm biển chỉ đường mang dòng chữ bạn đã quen: *Nếu trời mưa thì đường bên trái ngập nước.* Ở đó chưa ai kiểm tra xem biển có giữ lời không. Nhà ga gửi tới bốn tấm vé, mỗi vé ghi một ngày. Một mặt ghi thời tiết hôm ấy, mưa hoặc nắng, mặt kia ghi con đường, ngập hoặc khô. Bốn tấm vé nằm trên bàn, và mỗi tấm bạn chỉ thấy một mặt.

::: {.play #four-tickets}
![](figs/01-vi.svg)

**Phải lật những tấm vé nào thì mới biết biển có giữ lời trong cả bốn ngày hay không?** Đừng lật thừa tấm nào. Hãy nói to điều bạn đoán, chọn vé, rồi mới lật.

Trên giấy thì làm thế này. Cắt bốn tấm thẻ, ghi lên mỗi tấm một chữ: MƯA, NẮNG, NGẬP, KHÔ. Nhờ một người bạn ghi mặt sau, và cứ để bạn ấy gài bẫy, miễn là đúng luật. Rồi hãy nói bạn cần xem mặt sau của những tấm nào.
:::

Đây là câu trả lời. Đoán xong hãy đọc. Phần lớn mọi người chọn ngay tấm "mưa", và nhiều người chọn kèm tấm "ngập".

| Mặt trước ghi | Mặt sau có thể ghi | Mặt sau có làm biển sai được không? | Có lật không? |
|---|---|---|:---:|
| Mưa | ngập hoặc khô | được, nếu là "khô" | **có** |
| Nắng | ngập hoặc khô | không, ngày không mưa thì biển chẳng hứa gì | không |
| Ngập | mưa hoặc nắng | không, đường đã ngập thì lời hứa được giữ, hoặc chưa hề có lời hứa | không |
| Khô | mưa hoặc nắng | được, nếu là "mưa" | **có** |

Một tấm biển có chữ "nếu" chỉ sai trong một loại ngày, ngày mưa mà đường khô. Vậy ta cần những tấm vé có thể giấu một ngày như thế: "mưa" và "khô". Tấm "khô" chính là mệnh đề phản đảo đang làm việc. Nếu biển nói đúng thì đường khô nghĩa là trời không mưa, và điều ấy cũng phải xem. Trong trò chơi ở trên, mặt sau của tấm "khô" ghi "mưa". Biển đã nói sai, mà ai chỉ lật "mưa" và "ngập" thì không hề hay biết.

### 2. Bảng chân trị gấp từ một dải giấy

Lấy một dải giấy dài và gấp đôi lại. Mở ra: 2 ô. Gấp hai lần: 4 ô. Gấp ba lần: 8 ô. Mỗi lần gấp, số ô tăng gấp đôi. Mỗi chữ cái mới cũng làm số hàng của bảng chân trị tăng gấp đôi như vậy, vì mỗi hàng cũ nay phải viết hai lần, một lần với Đ, một lần với S.

Bây giờ ghi vào mỗi ô một hàng của chuỗi thứ ba trong chuyện 1.5, tức là Đ hoặc S cho từng chữ cái $t$, $p$, $q$. Ở đây $t$ là "tàu chạy từ sân ga số 2", $p$ là "ghi kẹt", $q$ là "đèn sáng". Rồi đọc lần lượt từng tấm biển, và gạch những ô mà ở đó biển sai.

| Điều cho sẵn | Gạch những ô nào | Số ô còn lại |
|---|---|---:|
| $t\lor p$ | 2 ô có cả $t$ và $p$ là S | 6 |
| $p\Rightarrow q$ | thêm 2 ô, có $p$ là Đ và $q$ là S | 4 |
| $\lnot q$ | thêm 3 ô, là mọi ô còn lại có $q$ là Đ | 1 |

![Hình 1. Dải giấy với tám ô. Con số trong ô bị gạch cho biết tấm biển thứ mấy đã gạch ô ấy.](figs/02-vi.svg)

Còn đúng một ô, và trong ô ấy $t$ là Đ. Lập luận hợp lệ chỉ là như thế: các tiền đề gạch bớt ô, và trong mỗi ô còn lại, kết luận đều đúng. Bỏ tiền đề cuối đi thì còn lại bốn ô. Một trong bốn ô ấy có $t$ là S, nên kết luận không còn được suy ra nữa.

### 3. Tấm thẻ tự nói về mình

Viết một câu lên mặt trước tấm thẻ và một câu khác lên mặt sau. Đặt lên mỗi mặt một đồng xu, mặt ngửa là đúng, mặt sấp là sai. Rồi thử cả bốn cách đặt đồng xu, và đếm xem có mấy cách mà không mặt nào cãi lại đồng xu của mình.

| Mặt trước ghi | Mặt sau ghi | Số cách khớp |
|---|---|---:|
| "Mặt sau đúng." | "Mặt trước đúng." | 2 |
| "Mặt sau sai." | "Mặt trước sai." | 2 |
| "Mặt sau đúng." | "Mặt trước sai." | 0 |
| "$2+2=4$." | "Mặt trước đúng." | 1 |

Tấm thứ ba là tấm mà chiếc hộp gỗ sồi không biết xếp vào đâu, trong phần câu hỏi của chuyện 1.1. Tấm ấy không có cách nào khớp. Tấm đầu thì êm hơn, nhưng cũng chẳng hơn gì. Hai mặt có thể cùng đúng, cũng có thể cùng sai, và không điều gì trên đời quyết định được là bên nào. Chỉ tấm cuối có một cách duy nhất, vì mặt trước nói về một thứ khác, ở ngoài tấm thẻ. Một câu nhận giá trị từ chính thứ mà câu ấy nói tới.

## Câu đố

Bốn câu đầu dành cho buổi tối, các câu sau dành cho lúc đã quá nửa đêm.

1. Câu nào là mệnh đề, và giá trị là gì? (a) $2^{10}>1000$. (b) "Số 91 có phải là số nguyên tố không?" (c) "91 là số nguyên tố." (d) "Hãy cộng 5 vào hai vế."
2. Viết phủ định mà không để chữ "không" đứng trước dấu ngoặc. (a) "12 chia hết cho 3 và chia hết cho 5." (b) "Nếu bếp nóng thì súp đã xong." Phủ định ở câu (a) có đúng không?
3. Trong năm câu sau, bốn câu nói cùng một điều. Câu nào không? (a) "Nếu tàu trễ thì tôi đi xe buýt." (b) "Tôi chỉ đi xe buýt nếu tàu trễ." (c) "Tàu chỉ trễ nếu tôi đi xe buýt." (d) "Nếu tôi không đi xe buýt thì tàu không trễ." (e) "Tôi đi xe buýt, hoặc tàu không trễ."
4. Hợp lệ hay không? (a) "Nếu mèo ngủ thì chuột nhảy múa. Chuột không nhảy múa. Vậy mèo không ngủ." (b) "Nếu đèn sáng thì có người ở nhà. Đèn không sáng. Vậy không có ai ở nhà." (c) "Chìa khóa ở trong áo khoác hoặc trong túi xách. Chìa khóa ở trong áo khoác. Vậy chìa khóa không ở trong túi xách." Chỉ được dùng những gì đã nói ra.
5. Trong toa ăn có các hiệp sĩ và những kẻ nói dối. Hiệp sĩ nói câu nào cũng đúng, kẻ nói dối nói câu nào cũng sai. Ông A nói về mình và cô B: "Trong hai chúng tôi có ít nhất một kẻ nói dối." Hai người ấy là ai?
6. Ông C là hiệp sĩ hoặc là kẻ nói dối. Ông nói: "Nếu tôi là hiệp sĩ thì chìa khóa nằm dưới tấm thảm." Chìa khóa ở đâu?
7. Hai công thức $p\Rightarrow(q\Rightarrow r)$ và $(p\land q)\Rightarrow r$ có nói cùng một điều không? Hãy chứng minh bằng các luật trong chuyện 1.4. Còn $(p\Rightarrow q)\Rightarrow r$ thì sao?
8. Bảng chân trị với hai chữ cái có thể có bao nhiêu cột khác nhau? Chứng tỏ rằng cột nào cũng dựng được từ $p$ và $q$ mà chỉ cần "không" và "và".

::: {.answers}
**Lời giải.**

1. (a) là mệnh đề có giá trị Đ, vì $2^{10}=1024$. (c) là mệnh đề có giá trị S, vì $91=7\cdot13$. Câu hỏi và câu sai bảo thì không phải là mệnh đề.
2. (a) 12 không chia hết cho 3, hoặc 12 không chia hết cho 5. Câu này đúng, vì 12 không chia hết cho 5. (b) Bếp nóng mà súp chưa xong.
3. Câu (b). Gọi $p$ là "tàu trễ", $q$ là "tôi đi xe buýt". Bốn câu kia đều nói $p\Rightarrow q$: câu (c) nói bằng chữ "chỉ", câu (d) là mệnh đề phản đảo, câu (e) là $\lnot p\lor q$. Còn câu (b) nói $q\Rightarrow p$, và đó là mệnh đề đảo.
4. (a) hợp lệ, đó là modus tollens. (b) không hợp lệ, đó là lỗi phủ định giả thiết: có người vẫn ngồi nhà trong bóng tối. (c) không hợp lệ. Chữ "hoặc" cho phép cả hai, còn việc một chiếc chìa khóa không thể ở hai nơi là một tiền đề mà chưa ai viết ra. Thêm tiền đề ấy vào thì lập luận hợp lệ.
5. A là hiệp sĩ, B là kẻ nói dối. Giả sử A là kẻ nói dối. Khi ấy trong hai người có ít nhất một kẻ nói dối, tức là kẻ nói dối đã nói đúng. Không thể thế được. Vậy A là hiệp sĩ, câu của ông đúng, và kẻ nói dối phải là B.
6. Dưới tấm thảm. Giả sử C là kẻ nói dối. Khi ấy "tôi là hiệp sĩ" sai, nên cả câu "nếu, thì" của ông đúng, mà kẻ nói dối không nói câu nào đúng. Vậy C là hiệp sĩ, câu "nếu, thì" đúng, phần đầu của câu cũng đúng. Theo modus ponens, chìa khóa nằm dưới tấm thảm.
7. Có. $p\Rightarrow(q\Rightarrow r)\equiv\lnot p\lor(\lnot q\lor r)$. Nhóm các phần lại theo cách khác, rồi dùng De Morgan: $\lnot p\lor\lnot q\equiv\lnot(p\land q)$. Ta được $\lnot(p\land q)\lor r$, tức là $(p\land q)\Rightarrow r$. Công thức cuối nói điều khác: khi cả ba chữ cái đều là S thì công thức ấy có giá trị S, còn hai công thức kia có giá trị Đ.
8. Bảng có 4 hàng, mỗi hàng có thể là Đ hoặc S, nên có $2\cdot2\cdot2\cdot2=16$ cột. Cột chỉ có một chữ Đ là một câu "và": hàng Đ, S ứng với $p\land\lnot q$, các hàng khác cũng thế. Cột có nhiều chữ Đ thì nối các phần ấy bằng "hoặc". Cột không có chữ Đ nào là $p\land\lnot p$. Còn "hoặc" thì không phải dụng cụ mới, vì $A\lor B\equiv\lnot(\lnot A\land\lnot B)$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Suy luận được với những câu nào? | Với mệnh đề: đúng hoặc sai, và không vừa đúng vừa sai | Câu hỏi, câu sai bảo, câu có chỗ trống, từ chưa rõ nghĩa |
| "Không", "và", "hoặc" làm gì? | Chỉ nhìn giá trị của từng phần | "Hoặc" cho phép cả hai. "Không phải cả hai" khác với "không thứ nào" |
| Câu "nếu, thì" sai khi nào? | Chỉ khi $p$ đúng mà $q$ sai | Khi $p$ sai, câu ấy chẳng hứa gì |
| Khi nào hai câu nói cùng một điều? | Khi hai cột khớp nhau ở mọi hàng | Mệnh đề phản đảo thì cùng nghĩa, mệnh đề đảo thì không |
| Khi nào một chuỗi lý lẽ đứng vững? | Khi không hàng nào làm mọi tiền đề đúng mà kết luận sai | Có khói chưa chắc tàu ở sân ga số 1 |
| Khi nào kết luận đúng? | Khi lập luận hợp lệ và các tiền đề đúng | Phải có người đi tới tận ngọn đèn |
| Ai kiểm tra được một chứng minh? | Người thấy được lý do, và chương trình không bỏ sót bước nào | Chương trình chỉ kiểm tra đúng khẳng định đã gõ vào |

::: {.verse}
**Lời của trạm gác**

| Đúng thì qua trạm đã đành,
|     Câu sai cũng lọt, miễn rành là sai.
| Hỏi han, van vỉ, thở dài,
|     Hộp đều trả lại, chẳng nài hỏi chi.
| Bao giờ chữ "nếu" vỡ đi?
|     Đầu thì đúng đó, cuối thì lại sai.
| Muốn tin lý lẽ của ai,
|     Soi cho đủ bảng, xem sai hàng nào.
:::

## Cánh cửa tiếp theo

![Hình 2. Hành lang trên tàu. Alice đã thử ba cánh cửa, và hành lang còn chạy tiếp sau khúc ngoặt.](figs/03-vi.svg)

Cô bé Alice không ngủ được, bèn đi dạo dọc hành lang. Cô Vernaxa đã gọi to rằng mọi cánh cửa đều đã khóa. Alice ấn tay nắm cửa thứ nhất, cửa khóa. Cô ấn cửa thứ hai rồi cửa thứ ba, cả hai cũng khóa. Qua cửa thứ ba, hành lang ngoặt sang một bên, và chẳng ai cho cô biết đoàn tàu dài bao nhiêu.

Cô nghĩ tới người thư ký, người chỉ có một chữ cái cho một câu. *Cánh cửa này đã khóa* là một câu tử tế ngay khi ta chỉ tay vào một cánh cửa, và khi ấy câu đúng hoặc sai. Nhưng cô Vernaxa có chỉ vào cánh cửa nào đâu. Chỉ một hơi, cô đã nói về tất cả các cánh cửa, kể cả những cánh ở sau khúc ngoặt. Ba cánh cửa khóa là ba ví dụ, mà từ sáng nay Alice đã biết ví dụ đáng giá đến đâu.

Một câu về một cánh cửa thì đúng hoặc sai. Còn một câu nói về mọi cánh cửa cùng một lúc thì sao? Và nếu câu ấy sai, phải đem gì tới cho trưởng tàu xem: cả một danh sách, hay chỉ một cánh cửa mở?
